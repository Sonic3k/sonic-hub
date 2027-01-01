// Walks a world's walk zone by machine: straight walks every `step` metres, east–west and north–south, the key held, on
// foot or on the scooter; and says of every stop and every pass WHAT it was, by what is DRAWN — the triangles of the
// tiles' and the sites' own meshes between his shin and his shoulder, and the trunks the plants stand on. It never asks
// the walker's own solids, so it can tell when they and the picture disagree:
//   through    his body went 6 cm and more into something drawn as solid (a gate drawn shut is one: A1e)
//   unseen     he stood still with nothing drawn before him (the zone's own edge, water, and a site's floor that ends a step too high to go down: apart)
//   wedged     he stood still though a way lay open within a metre to a side, or could go no way at all
// Run from the module's folder after a build:
//   node tools/walksweep.mjs <out.json> [foot|ride] [x|z|xz] [step=50] [zone=anza] [from line, to line]
// places/south-bay/checks.mjs runs a sample of the same (SAMPLE below), held to 0 / 0 / 0.
import fs from 'fs';

/** in the page: window.__sweep.line({ axis, c, from, to, ride }) → { m, stops, passes } */
export const SWEEP = () => {
  const W = window.__world, T = 500, R = W.walker().radius, LO = 0.35, HI = 1.4, C = 2, IN = 0.06;
  const wait = ms => new Promise(f => setTimeout(f, ms));
  const hash = (a, b, c) => { let h = (Math.imul(a | 0, 374761393) + Math.imul(b | 0, 668265263) + Math.imul(c | 0, 1274126177)) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return (h ^ (h >>> 16)) >>> 0; };
  const inP = (P, x, z) => { let c = false; for (let i = 0, n = P.length >> 1, j = n - 1; i < n; j = i++) { const xi = P[2 * i], zi = P[2 * i + 1], xj = P[2 * j], zj = P[2 * j + 1]; if ((zi > z) !== (zj > z) && x < xi + (z - zi) / (zj - zi) * (xj - xi)) c = !c; } return c; };
  const segD = (x, z, ax, az, bx, bz) => { const dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz, t = l2 < 1e-12 ? 0 : Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / l2)); return Math.hypot(ax + dx * t - x, az + dz * t - z); };
  const BL = ['block wall', 'chain link', 'steel pickets', 'board fence', 'hedge', 'ivy wall', 'white pickets', 'stucco wall', 'split-face wall', 'breeze block', 'cable rail', 'screened chain link'];
  const SK = { 0: 'sign post', 1: 'sign post', 2: 'hydrant', 3: 'cabinet', 4: 'mailbox', 5: 'name board', 6: 'pedestal', 7: 'pole sign', 9: 'pier', 10: 'monument sign', 12: 'chimney', 13: 'screen', 17: 'bollard', 18: 'street-name post', 19: 'sign post', 20: 'arbor' };

  /* what the tile's file says stands where (only to NAME what was met) */
  function names(t, ox, oz) {
    const pts = [], fences = [], ways = [], water = (t.a || []).filter(a => a[0] === 4).map(a => a.slice(1).map((v, i) => v / 10 + (i % 2 ? oz : ox)));
    for (const k of t.k || []) { const n = (k.length - 1) >> 2; let x = 0, z = 0, pa = null; for (let i = 0; i < n; i++) { x += k[1 + 4 * i]; z += k[2 + 4 * i]; const a = [ox + x / 100, oz + z / 100, ox + (x + k[3 + 4 * i]) / 100, oz + (z + k[4 + 4 * i]) / 100]; if (pa && k[0] < 6) ways.push([pa[0], pa[1], a[0], a[1], a[2], a[3], pa[2], pa[3]]); pa = a; } }
    for (const r of t.r || []) { const hw = r[0] / 10; for (let i = 2; i + 3 < r.length; i += 2) { const ax = ox + r[i] / 10, az = oz + r[i + 1] / 10, bx = ox + r[i + 2] / 10, bz = oz + r[i + 3] / 10, l = Math.hypot(bx - ax, bz - az) || 1, nx = -(bz - az) / l * hw, nz = (bx - ax) / l * hw; ways.push([ax + nx, az + nz, bx + nx, bz + nz, bx - nx, bz - nz, ax - nx, az - nz]); } }
    for (const w of t.bl || []) for (let i = 2; i + 3 < w.length; i += 2) fences.push([BL[w[0] & 15], ox + w[i] / 10, oz + w[i + 1] / 10, ox + w[i + 2] / 10, oz + w[i + 3] / 10, (w[0] & 15) === 4 && !(w[0] >> 10) && w[1] >= 1000 ? Math.floor(w[1] / 1000) / 20 + 0.25 : 0.65]);   // (w31: a wide hedge)
    const add = (n, x, z, r) => pts.push([n, ox + x / 10, oz + z / 10, r]);
    for (const q of t.sk || []) if (SK[q[0]]) add(SK[q[0]], q[1], q[2], Math.max(0.6, q[5] / 200 + 0.5));
    for (const q of t.pw || []) add(q[0] === 0 ? 'lattice tower' : 'power pole', q[1], q[2], q[0] === 0 ? 7 : q.length > 5 ? 5 : 0.8);
    for (const q of t.s || []) add('signal pole', q[0], q[1], 0.7);
    for (const q of t.bs || []) add('bus stop', q[0], q[1], 5);
    for (const q of t.py || []) add('pylon sign', q[0], q[1], 2.6);
    for (const p of t.p || []) if (p[0] === 2) add('street light', p[1], p[2], 0.6); else if (p[0] === 4) add('stop sign post', p[1], p[2], 0.5);
    return { pts, fences, ways, water, blds: (t.b || []).map(b => b.slice(2).map((v, i) => v / 10 + (i % 2 ? oz : ox))) };
  }
  function nameOf(I, x, z) {
    for (const [n, ax, az, bx, bz, r_] of I.fences) if (segD(x, z, ax, az, bx, bz) < r_) { const l = Math.hypot(bx - ax, bz - az) || 1; const t = Math.max(0, Math.min(1, ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / l / l)), px = ax + (bx - ax) * t, pz = az + (bz - az) * t; return I.ways.some(P => inP(P, px, pz)) ? 'gate over a way' : n; }
    let best = null, bd = 1e9; for (const [n, px, pz, r] of I.pts) { const d = Math.hypot(px - x, pz - z); if (d < r && d / r < bd) { bd = d / r; best = n; } }
    if (best) return best;
    for (const P of I.blds) for (let i = 0, n = P.length >> 1, j = n - 1; i < n; j = i++) if (segD(x, z, P[2 * i], P[2 * i + 1], P[2 * j], P[2 * j + 1]) < 3.5) return "a building's part";
    return 'other';
  }

  /* the drawn triangles that reach between LO and HI, filed in cells of 2 m */
  const held = new Map();                                                          // 'i_j' or a site's id → { cells, tri: [], what: [], info }
  const key = (i, j) => i * 100000 + j;
  function filer() {
    const F = { cells: new Map(), tri: [], what: [] };
    F.add = (a, w) => {
      const id = F.what.length; F.what.push(w); for (let q = 0; q < 9; q++) F.tri.push(a[q]);
      const x0 = Math.floor(Math.min(a[0], a[3], a[6]) / C), x1 = Math.floor(Math.max(a[0], a[3], a[6]) / C), z0 = Math.floor(Math.min(a[2], a[5], a[8]) / C), z1 = Math.floor(Math.max(a[2], a[5], a[8]) / C);
      for (let i = x0; i <= x1; i++) for (let j = z0; j <= z1; j++) { const k = key(i, j); let c = F.cells.get(k); if (!c) F.cells.set(k, c = []); c.push(id); }
    };
    /** (A2e) all in: packed — the lists of a tile's drawn triangles took a gigabyte of the page, half its things in arrays of arrays */
    F.seal = () => {
      F.tri = Float64Array.from(F.tri); let n = 0; for (const c of F.cells.values()) n += c.length; F.at = new Map(); F.from = new Int32Array(F.cells.size + 1); F.ids = new Int32Array(n); let q = 0, o = 0;
      for (const [k, c] of F.cells) { F.at.set(k, q); F.ids.set(c, o); o += c.length; F.from[++q] = o; } F.cells = null; F.add = null; return F;
    };
    return F;
  }
  function takeMesh(F, m, what, y0, y1, only, mass) {                              // (mass: of a plant only what has no air in it — a hedge's body — by the cell of the leaves' picture it wears)
    const uv = mass && m.geometry.attributes.uv.array;
    const g = m.geometry, p = g.attributes.position.array, ix = g.index ? g.index.array : null, n = ix ? ix.length : p.length / 3, mats = [], e0 = m.matrixWorld.elements;
    if (m.isInstancedMesh) { const M = m.matrixWorld.clone(); for (let k = 0; k < m.count; k++) { m.getMatrixAt(k, M); M.premultiply(m.matrixWorld); mats.push(M.elements.slice()); } } else mats.push(e0);
    const a = new Float64Array(9);
    for (const e of mats) for (let k = 0; k + 2 < n; k += 3) {
      if (uv) { let all = true; for (let q = 0; q < 3; q++) { const v = 2 * (ix ? ix[k + q] : k + q); if (!(uv[v] > 0.249 && uv[v] < 0.501 && uv[v + 1] > 0.499)) all = false; } if (!all) continue; }
      let lo = 1e9, hi = -1e9;
      for (let q = 0; q < 3; q++) { const v = 3 * (ix ? ix[k + q] : k + q), x = p[v], y = p[v + 1], z = p[v + 2]; const Y = e[1] * x + e[5] * y + e[9] * z + e[13]; a[3 * q] = e[0] * x + e[4] * y + e[8] * z + e[12]; a[3 * q + 1] = Y; a[3 * q + 2] = e[2] * x + e[6] * y + e[10] * z + e[14]; if (Y < lo) lo = Y; if (Y > hi) hi = Y; }
      if (hi < y0 || lo > y1) continue; if (only && !only(a)) continue; F.add(a, what);
    }
  }
  const pools = {}, carShapes = new Map();
  /** the triangles of a kind of parked car, in its own axes, filed as a tile's are */
  function carOf(kind) {
    if (carShapes.has(kind)) return carShapes.get(kind); const F = filer(), g = W.carShape(kind).attributes.position.array;
    for (let v = 0; v < g.length; v += 9) { const lo = Math.min(g[v + 1], g[v + 4], g[v + 7]), hi = Math.max(g[v + 1], g[v + 4], g[v + 7]); if (hi >= 0.36 && lo <= 1.5) F.add(g.subarray(v, v + 9), 'parked car'); }
    carShapes.set(kind, F.seal()); return F;
  }
  /** the triangles of a grown tree's shape that start at its foot (its trunk as far as the first fork), or of a shrub all of its leaves' [height, how far out, how large] */
  const stemsHeld = new Map();
  function stemOf(grown, sp, which) {
    const at = sp + '.' + which; if (stemsHeld.has(at)) return stemsHeld.get(at);
    const g = grown.unit(sp, true, which), p = g.attributes.position.array, ix = g.index.array, out = []; let leaves = null;
    if (sp === 12) { leaves = []; for (let k = 0; k < ix.length; k += 3) { const [a, b, c] = [0, 1, 2].map(q => p.subarray(3 * ix[k + q], 3 * ix[k + q] + 3)), u = [0, 1, 2].map(q => b[q] - a[q]), v = [0, 1, 2].map(q => c[q] - a[q]); const A = Math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]) / 8; for (const e of [a, b, c, [0, 1, 2].map(q => (a[q] + b[q] + c[q]) / 3)]) leaves.push([e[1], Math.hypot(e[0], e[2]), A]); } leaves.sort((a, b) => a[1] - b[1]); }
    else for (let k = 0; k < ix.length; k += 3) if ([0, 1, 2].some(q => p[3 * ix[k + q] + 1] < 0.012 && Math.hypot(p[3 * ix[k + q]], p[3 * ix[k + q] + 2]) < 0.2)) for (let q = 0; q < 3; q++) out.push(p[3 * ix[k + q]], p[3 * ix[k + q] + 1], p[3 * ix[k + q] + 2]);
    const o = leaves ? { leaves } : Float64Array.from(out); stemsHeld.set(at, o); return o;
  }
  const half = (L, h) => { const M = L.filter(l => l[0] * h > 0.36 && l[0] * h < 1.5), all = M.reduce((a, l) => a + l[2], 0); let n = 0; for (const l of M) { n += l[2]; if (n >= all / 2) return l[1]; } return 0; };
  async function tileOf(i, j) {
    const k = i + '_' + j; if (held.has(k)) return held.get(k);
    const grp = W.scene().getObjectByName(`tile ${i} ${j}`); if (!grp) return null;
    const t = await fetch(`/world/south-bay/tiles/${k}.json`).then(r => (r.ok ? r.json() : null)); if (!t) return null;
    const F = filer(); F.info = names(t, i * T, j * T);
    for (const m of grp.children) {
      if (m.name === 'plain' || m.name === 'conc') takeMesh(F, m, '', 0.36, 1.5);
      else if (m.name === 'walls') takeMesh(F, m, 'building', 0.36, 1.5);
      else if (m.name === 'palms' && !(W.woods && W.woods())) takeMesh(F, m, 'palm', 0.36, 1.5);
      else if (m.name === 'green') takeMesh(F, m, '', 0.36, 1.5, null, true);   // (w28: a hedge, an ivy wall, a shrub of leaves: its body; the loose sprays on it give way)
    }
    // a fence of bars is drawn by its posts and rails (its pickets only near a route): between them it is as closed as it looks,
    // its plane from rail to rail — for as far as its top rail is DRAWN (a piece cut at a way's edge has none there)
    const rail = new Map(), plain = grp.children.find(m => m.name === 'plain'), RC = 2;                 // (E5: the rails' own ends, exactly — a rail as drawn, filed by cells of 2 m; before, followed in steps of 10 cm)
    if (plain) { const v = plain.geometry.attributes.position.array; for (let k = 0; k + 8 < v.length; k += 9) { const lo = Math.min(v[k + 1], v[k + 4], v[k + 7]), hi = Math.max(v[k + 1], v[k + 4], v[k + 7]); if (lo < 0.3 || hi > 3 || hi - lo < 0.035 || hi - lo > 0.065) continue; let far = 0, a = 0, b = 3; for (const [p, q] of [[0, 3], [3, 6], [0, 6]]) { const d = Math.hypot(v[k + p] - v[k + q], v[k + p + 2] - v[k + q + 2]); if (d > far) { far = d; a = p; b = q; } } const r = [v[k + a], v[k + a + 2], v[k + b], v[k + b + 2]], put = new Set(); for (let s = 0, m = Math.ceil(far) || 1; s <= m; s++) put.add(Math.floor((r[0] + (r[2] - r[0]) * s / m) / RC) + ',' + Math.floor((r[1] + (r[3] - r[1]) * s / m) / RC)); for (const c of put) { if (!rail.has(c)) rail.set(c, []); rail.get(c).push(r); } } }
    for (const w of t.bl || []) if ([1, 2, 6, 10].includes(w[0] & 15)) { const y0 = (w[0] >> 10) / 10, y1 = y0 + (w[1] % 1000) / 10; if (y1 <= 0.36) continue; for (let q = 2; q + 3 < w.length; q += 2) { const ax = w[q] / 10, az = w[q + 1] / 10, dx = w[q + 2] / 10 - ax, dz = w[q + 3] / 10 - az, len = Math.hypot(dx, dz); if (len < 0.02) continue; const ux = dx / len, uz = dz / len, near = new Set(), on = [];
      for (let s = 0, m = Math.ceil(len); s <= m; s++) { const ci = Math.floor((ax + dx * s / m) / RC), cj = Math.floor((az + dz * s / m) / RC); for (let a = -1; a <= 1; a++) for (let c = -1; c <= 1; c++) for (const r of rail.get((ci + a) + ',' + (cj + c)) || []) near.add(r); }
      for (const r of near) { const P = [0, 2].map(e => [(r[e] - ax) * ux + (r[e + 1] - az) * uz, Math.abs(-(r[e] - ax) * uz + (r[e + 1] - az) * ux)]); if (P[0][1] > 0.04 || P[1][1] > 0.04) continue; const s0 = Math.max(0, Math.min(P[0][0], P[1][0])), s1 = Math.min(len, Math.max(P[0][0], P[1][0])); if (s1 - s0 > 0.01) on.push([s0, s1]); }
      on.sort((p, q) => p[0] - q[0]); const runs = []; for (const [s0, s1] of on) { const z = runs[runs.length - 1]; if (z && s0 < z[1] + 0.01) z[1] = Math.max(z[1], s1); else runs.push([s0, s1]); }
      for (const [s0, s1] of runs) { const x0 = i * T + ax + ux * s0, z0 = j * T + az + uz * s0, x1 = i * T + ax + ux * s1, z1 = j * T + az + uz * s1; F.add([x0, y0, z0, x1, y0, z1, x1, y1, z1], ''); F.add([x0, y0, z0, x1, y1, z1, x0, y1, z0], ''); } } }
    /* (1/1/2027) a tree grown beforehand (engine/world/woods.js), out of its own drawn shape, set down as the page sets it: its trunk from the foot to its first fork; of a shrub what half its leaves at his height lie within (its loose ones give way) */
    const grown = W.woods && W.woods(), rows = grown && W.treesOf(i, j);
    /* … and a palm's stem, wherever it is drawn just now (among the near ones his own square has none in its place) */
    { const P = grown && W.palmsOf(i, j), g = P && P.length && grown.bole, p = g && g.attributes.position.array, ix = g && g.index.array, a = new Float64Array(9);
      if (g) for (let k = 0; k < P.length; k += 6) { const x = i * T + P[k], z = j * T + P[k + 1], h = P[k + 2], c = Math.cos(P[k + 3]), w = Math.sin(P[k + 3]), cl = Math.cos(P[k + 4] * 0.08), sl = Math.sin(P[k + 4] * 0.08);
        for (let v = 0; v < ix.length; v += 3) { let lo = 1e9, hi = -1e9; for (let q = 0; q < 3; q++) { const o = 3 * ix[v + q], X = p[o] * cl - p[o + 1] * h * sl, Y = p[o] * sl + p[o + 1] * h * cl, Z = p[o + 2]; a[3 * q] = x + X * c + Z * w; a[3 * q + 1] = Y; a[3 * q + 2] = z - X * w + Z * c; lo = Math.min(lo, Y); hi = Math.max(hi, Y); } if (hi > 0.36 && lo < 1.5) F.add(a, 'palm'); } } }
    if (rows) for (let k = 0; k < rows.length; k += 6) {
      const [px, pz, s, ry, tall, tk] = rows.slice(k, k + 6), sp = (tk >> 4) & 15, c = Math.cos(ry), w = Math.sin(ry), stem = stemOf(grown, sp, (k / 6) % grown.shapes(sp)), a = new Float64Array(9), x = i * T + px, z = j * T + pz;
      if (stem.leaves) { const r = half(stem.leaves, s * tall) * s, n = 24; if (r) for (let v = 0; v < n; v++) { const a0 = v / n * 6.2832, a1 = (v + 1) / n * 6.2832, x0 = x + r * Math.cos(a0), z0 = z + r * Math.sin(a0), x1 = x + r * Math.cos(a1), z1 = z + r * Math.sin(a1); F.add([x0, 0, z0, x1, 0, z1, x1, 2, z1], 'tree trunk'); F.add([x0, 0, z0, x1, 2, z1, x0, 2, z0], 'tree trunk'); } continue; }
      for (let v = 0; v < stem.length; v += 9) { for (let q = 0; q < 9; q += 3) { const X = stem[v + q] * s, Z = stem[v + q + 2] * s; a[q] = x + X * c + Z * w; a[q + 1] = stem[v + q + 1] * s * tall; a[q + 2] = z - X * w + Z * c; } F.add(a, 'tree trunk'); }
    }
    for (const p of t.p || []) if (p[0] === 0 && !rows) {                             // a tree's trunk: the first ring's radius of its own drawn shape, on a square of that size
      const sp = Math.min(12, Math.max(0, p[3] | 0)), g = W.treeShape(sp);
      if (!pools[sp]) { const q = g.attributes.position.array; let r = 0; if (sp === 12) r = 0.6; else for (let v = 0; v < 6; v++) r = Math.max(r, Math.hypot(q[3 * v], q[3 * v + 2])); pools[sp] = r; }
      const s = p[4] / 10, r = pools[sp] * s * 0.8, x = i * T + p[1] / 10, z = j * T + p[2] / 10, n = 8;
      for (let v = 0; v < n; v++) { const a0 = v / n * 6.2832, a1 = (v + 1) / n * 6.2832; F.add([x + r * Math.cos(a0), 0, z + r * Math.sin(a0), x + r * Math.cos(a1), 0, z + r * Math.sin(a1), x + r * Math.cos(a0), 2, z + r * Math.sin(a0)], 'tree trunk'); }
    }
    F.cars = new Map();                                                             // (A3) a parked car: the whole one, as it is drawn when he is by it (fleet.js), wherever he is now — (A3e) its kind's triangles held ONCE, for every car of that kind: written out car by car they were most of the page's memory on a long walk
    for (const p of t.p || []) if (p[0] === 5) {
      const x = i * T + p[1] / 10, z = j * T + p[2] / 10, a = -Math.PI / 2 - p[3] * Math.PI / 180, q = [x, z, Math.cos(a), Math.sin(a), carOf(W.carKindAt(p[1] / 10, p[2] / 10))];
      const o = key(Math.floor(x / 4), Math.floor(z / 4)); let l = F.cars.get(o); if (!l) F.cars.set(o, l = []); l.push(q);
    }
    held.set(k, F.seal()); return F;
  }
  function siteOf(g) {
    const F = filer(); g.traverse(m => { if (!m.isMesh || !m.geometry || !m.geometry.attributes.position) return; const mt = [].concat(m.material)[0]; const plants = !!(mt && mt.userData && mt.userData.plants); if (mt && mt.alphaTest > 0 && !plants) return; for (let q = m; q && q !== g; q = q.parent) if (!q.visible && !/fine/.test(q.name)) { if (q.parent !== g) return; } m.updateWorldMatrix(true, false); takeMesh(F, m, g.name + ' · ' + (plants ? 'hedge' : m.name || (m.parent && m.parent.name) || 'part'), 0.36, 6, null, plants); });
    held.set(g.name, F.seal()); return F;
  }
  let near = [];
  async function hold(x, z) {
    near = [];
    for (let i = Math.floor((x - 330) / T); i <= Math.floor((x + 330) / T); i++) for (let j = Math.floor((z - 330) / T); j <= Math.floor((z + 330) / T); j++) {   // (a building is drawn by the tile its middle lies in: the campus's largest reaches 165 m into the next)
      const F = await tileOf(i, j); if (F) near.push(F); }
    for (const g of W.scene().children) if (/^site /.test(g.name) && g.visible) near.push(held.get(g.name) || siteOf(g));
    if (held.size > near.length + 6) for (const k of held.keys()) { if (held.size <= near.length + 3) break; if (!near.includes(held.get(k))) held.delete(k); }
  }
  /** how far what is drawn between LO and HI over his feet lies from (x, z) — looked for within `far` — and what it is */
  const poly = new Float64Array(24);
  function drawn(x, z, feet, far = 0.4) {
    let best = far, F0 = null, id0 = -1; const lo = feet + LO, hi = feet + HI;
    const look = (F, x, z) => {
      const i0 = Math.floor((x - far) / C), i1 = Math.floor((x + far) / C), j0 = Math.floor((z - far) / C), j1 = Math.floor((z + far) / C);
      for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) { const r = F.at.get(key(i, j)); if (r !== undefined) for (let u = F.from[r]; u < F.from[r + 1]; u++) { const id = F.ids[u];
        const o = 9 * id, t = F.tri; let n = 0;                                          // the triangle cut to the band, seen from above
        for (let q = 0; q < 3; q++) {
          const a = o + 3 * q, b = o + 3 * ((q + 1) % 3), ya = t[a + 1], yb = t[b + 1];
          if (ya >= lo && ya <= hi) { poly[2 * n] = t[a]; poly[2 * n + 1] = t[a + 2]; n++; }
          const cut = []; for (const L of [lo, hi]) if ((ya < L) !== (yb < L)) cut.push((L - ya) / (yb - ya)); if (cut.length > 1 && cut[0] > cut[1]) cut.reverse();
          for (const f of cut) { poly[2 * n] = t[a] + (t[b] - t[a]) * f; poly[2 * n + 1] = t[a + 2] + (t[b + 2] - t[a + 2]) * f; n++; }
        }
        if (!n) continue; let d = 1e9, c = false;
        for (let q = 0, w = n - 1; q < n; w = q++) { const ax = poly[2 * w], az = poly[2 * w + 1], bx = poly[2 * q], bz = poly[2 * q + 1]; d = Math.min(d, segD(x, z, ax, az, bx, bz)); if ((az > z) !== (bz > z) && x < ax + (z - az) / (bz - az) * (bx - ax)) c = !c; }
        if (c && n > 2) d = 0;
        if (d < best) { best = d; F0 = F; id0 = id; }
      } }
    };
    for (const F of near) {
      look(F, x, z);
      if (F.cars) for (let i = Math.floor((x - far) / 4) - 1, n = i + 3; i <= n; i++) for (let j = Math.floor((z - far) / 4) - 1, m = j + 3; j <= m; j++) for (const [cx, cz, c, s, S] of F.cars.get(key(i, j)) || []) {
        const dx = x - cx, dz = z - cz; if (dx * dx + dz * dz < (far + 4) ** 2) look(S, dx * c - dz * s, dx * s + dz * c);      // (he, in the car's own axes)
      }
    }
    return { d: best, what: () => { if (!F0) return null; const w = F0.what[id0]; if (w) return w; const o = 9 * id0, t = F0.tri; let bx = 0, bz = 0, bd = 1e9; for (let q = 0; q < 3; q++) for (let f = 0; f <= 10; f++) { const a = o + 3 * q, b = o + 3 * ((q + 1) % 3), px = t[a] + (t[b] - t[a]) * f / 10, pz = t[a + 2] + (t[b + 2] - t[a + 2]) * f / 10, dd = Math.hypot(px - x, pz - z); if (dd < bd) { bd = dd; bx = px; bz = pz; } } return nameOf(F0.info, bx, bz); } };
  }
  const pressed = (code, down) => dispatchEvent(new KeyboardEvent(down ? 'keydown' : 'keyup', { code, key: code.replace(/^Key/, '').toLowerCase(), bubbles: true }));
  const HEAD = { x: 90, z: 180 };
  const areas = W.walks().flatMap(w => w.area.filter(Array.isArray));
  const clear = (x, z, feet) => (W.zoneFree(x, z) || areas.some(a => x >= a[0] && x <= a[2] && z >= a[1] && z <= a[3])) && drawn(x, z, feet).d >= R + 0.01;
  async function settle(x, z) { W.step(1e-6); for (let k = 0; k < 400 && !W.settled(1); k++) { W.step(1e-6); await wait(15); } await hold(x, z); }

  async function line({ axis, c, from, to, ride }) {
    const dx = axis === 'x' ? 1 : 0, dz = 1 - dx, at = s => (dx ? [s, c] : [c, s]), out = { axis, c, m: 0, stops: [], passes: [], ms: 0, steps: 0 }, dt = ride ? 1 / 60 : 1 / 25;
    let s = from, held0 = null; const button = document.getElementById('f-ride');
    while (s < to) {
      // the next place on the line a person can stand
      let p = at(s); if (!held0 || Math.hypot(p[0] - held0[0], p[1] - held0[1]) > 45) { W.footTo(p[0], p[1], HEAD[axis], -4); await settle(...p); held0 = p; }
      if (!W.zoneFree(p[0], p[1]) || drawn(p[0], p[1], Math.max(0, W.zoneFloor(p[0], p[1]))).d < R + 0.03 || (W.standable && !W.standable(p[0], p[1]))) { s += 0.25; continue; }
      W.footTo(p[0], p[1], HEAD[axis], -4); { const a = W.walker().at(); if (Math.hypot(a[0] - p[0], a[2] - p[1]) > 0.02) { W.walker().setPose(p[0], a[1], p[1], HEAD[axis], -4); } if (!W.foot().zone) { s += 0.25; continue; } }   // (near a site he is put on the site's own ground: from there to where the line is)
      if (ride) { button.click(); if (!W.foot().riding) { W.step(1e-6); button.click(); } }
      let q = W.walker().at(), high = { y: W.walker().feet, x: q[0], z: q[2] }, still = 0, open = null, mark = { s, t: 0 }, time = 0; pressed('KeyW', true); const s0 = s;
      for (;;) {
        const t0 = performance.now(); W.step(dt); out.ms += performance.now() - t0; out.steps++; time += dt;
        const n = W.walker().at(), ds = (n[0] - q[0]) * dx + (n[2] - q[2]) * dz, L = Math.hypot(n[0] - q[0], n[2] - q[2]), feet = W.walker().feet, k = Math.max(1, Math.ceil(L / 0.06));
        if (feet >= high.y || Math.hypot(n[0] - high.x, n[2] - high.z) > 0.6) high = { y: feet, x: n[0], z: n[2] };     // (stepping down off a low wall he brushes it: what is under the ground he left is not in his way)
        for (let u = 1; u <= k; u++) {                                                // what his body went into, on the way of this step
          const x = q[0] + (n[0] - q[0]) * u / k, z = q[2] + (n[2] - q[2]) * u / k, h = drawn(x, z, high.y, R - IN);
          if (h.d < R - IN) { const w = h.what(); if (!open || open.what !== w || Math.hypot(x - open.x1, z - open.z1) > 0.6) { open = { what: w, x: +x.toFixed(2), z: +z.toFixed(2), deep: 0, x1: x, z1: z }; out.passes.push(open); } open.x1 = x; open.z1 = z; open.deep = Math.max(open.deep, +(R - h.d).toFixed(2)); }
        }
        q = n; s = dx ? n[0] : n[2]; const lat = dx ? n[2] - c : n[0] - c;
        still = L < 0.2 * 1.75 * dt ? still + dt : 0;                                      // (he moves on, or along what he met: not standing)
        if (s > mark.s + 1) mark = { s, t: time };
        if (Math.hypot(n[0] - held0[0], n[2] - held0[1]) > 45) { pressed('KeyW', false); await settle(n[0], n[2]); held0 = [n[0], n[2]]; pressed('KeyW', true); }
        if (s >= to) break;
        const round = time - mark.t > 8; if (still < 0.5 && !round) { if (Math.abs(lat) > 4) break; continue; }
        /* he stands: what is before him? */
        const x = n[0], z = n[2], f = drawn(x + dx * 0.15, z + dz * 0.15, feet, 0.28) /* (1/1/2027: 0.24 till then. A house holds him by its outline widened square, a quarter metre: its corner, met with his shoulder, is up to 0.27 from there) */, e = { x: +x.toFixed(2), z: +z.toFixed(2), what: f.what(), kind: 'drawn' };
        /* (A3) one of the other cars before him, which is drawn too but not by the tiles: he waits till it is by; if it stands there for him, it is what stopped him */
        if (!e.what && W.traffic && W.traffic() && W.traffic().cars.some(c => { const a = x + dx * 0.15 - c.x, b = z + dz * 0.15 - c.z, ca = Math.cos(c.a), sa = Math.sin(c.a); return Math.abs(c.y - feet) < 2 && Math.hypot(Math.max(0, Math.abs(a * ca + b * sa) - c.half), Math.max(0, Math.abs(-a * sa + b * ca) - c.wide / 2)) < 0.45; })) {
          if (time - mark.t < 20) { still = 0; continue; } e.what = 'one of the other cars'; e.wedged = false; out.stops.push(e); break; }
        if (!e.what) { const ax = x + dx * 0.35, az = z + dz * 0.35; e.kind = !W.zoneHas(ax, az) ? 'edge' : near.some(F => F.info && F.info.water.some(P => { for (let i = 0, n = P.length >> 1, j = n - 1; i < n; j = i++) if (segD(ax, az, P[2 * i], P[2 * i + 1], P[2 * j], P[2 * j + 1]) < 0.35) return true; return inP(P, ax, az); })) ? 'water' : W.zoneFree(ax, az) && feet - W.zoneFloor(ax, az) > 0.6 ? 'drop' : 'unseen'; }
        if (e.kind !== 'edge' && e.kind !== 'drop') for (const sg of [1, -1]) { if (e.way) break; for (let o = 0.1; o <= 1.001; o += 0.1) { const lx = x + dz * sg * o, lz = z + dx * sg * o; if (!clear(lx, lz, feet)) break; let go = true; for (let a = 0.1; a <= 0.8; a += 0.1) if (!clear(lx + dx * a, lz + dz * a, feet)) { go = false; break; } if (go) { e.way = +(sg * o).toFixed(1); break; } } }
        if (!ride) { let most = 0; for (let a = 0; a < 360; a += 45) { W.walker().setPose(n[0], n[1], n[2], HEAD[axis] + a, -4); for (let u = 0; u < 5; u++) W.step(dt); const v = W.walker().at(); most = Math.max(most, Math.hypot(v[0] - n[0], v[2] - n[2])); } if (most < 0.12) e.fast = true; W.walker().setPose(n[0], n[1], n[2], HEAD[axis], -4); }
        e.wedged = !!(e.way || e.fast); out.stops.push(e); break;
      }
      pressed('KeyW', false); W.step(1e-6); out.m += Math.max(0, s - s0); s = Math.max(s, s0) + 0.3;
    }
    for (const p of out.passes) { delete p.x1; delete p.z1; }
    return out;
  }
  window.__sweep = { line, drawn, hold, settle, clear };
};
/** the counts of a set of lines: { m, stops by what, through by what, unseen, wedged, edge, water, gates } */
export function tally(lines) {
  const by = (o, k) => { o[k] = (o[k] || 0) + 1; }, T = { lines: lines.length, km: 0, stopped: {}, through: {}, edge: 0, water: 0, drop: 0, unseen: [], wedged: [], ms: 0, steps: 0 };
  for (const l of lines) {
    T.km += l.m / 1000; T.ms += l.ms; T.steps += l.steps;
    for (const p of l.passes) by(T.through, p.what);
    for (const s of l.stops) { if (s.wedged) T.wedged.push(s); if (s.kind === 'drawn') by(T.stopped, s.what); else if (s.kind === 'unseen') T.unseen.push(s); else T[s.kind]++; }
  }
  T.passes = Object.values(T.through).reduce((a, b) => a + b, 0); T.stops = Object.values(T.stopped).reduce((a, b) => a + b, 0);
  return T;
}
/** the lines of a zone's box, every `step` metres each way */
export function linesOf(box, axes = 'xz', step = 50) {
  const L = []; if (axes.includes('x')) for (let z = Math.ceil(box[1] / step) * step + step / 2; z < box[3]; z += step) L.push({ axis: 'x', c: z, from: box[0], to: box[2] });
  if (axes.includes('z')) for (let x = Math.ceil(box[0] / step) * step + step / 2; x < box[2]; x += step) L.push({ axis: 'z', c: x, from: box[1], to: box[3] });
  return L;
}
export const say = T => `${T.lines} lines, ${T.km.toFixed(1)} km, ${T.steps} steps of ${(T.ms / Math.max(1, T.steps)).toFixed(3)} ms\n  THROUGH ${T.passes}: ${JSON.stringify(T.through)}\n  UNSEEN ${T.unseen.length} (the zone's edge ${T.edge}, water ${T.water}, a drop of over 0.6 m ${T.drop}): ${JSON.stringify(T.unseen.slice(0, 12).map(s => [s.x, s.z]))}\n  WEDGED ${T.wedged.length}: ${JSON.stringify(T.wedged.slice(0, 12).map(s => [s.x, s.z, s.what, s.way || (s.fast ? 'fast' : 'round and round')]))}\n  stopped by what is drawn ${T.stops}: ${JSON.stringify(T.stopped)}`;

if (import.meta.url === 'file://' + process.argv[1]) {
  const { launch, open } = await import('./lib.mjs'), { ZONES_AT } = await import('./walkflood.mjs');
  const [out, how = 'foot', axes = 'xz', step = '50', zone = 'anza', a = '0', b = '999'] = process.argv.slice(2), browser = await launch();
  const { page, logs } = await open(browser, { width: 320, height: 240, mobile: false, place: 'south-bay', query: ZONES_AT[zone] });
  await page.evaluate(SWEEP);
  const ring = await page.evaluate(z => window.__world.zone(z).ring, zone), xs = ring.filter((_, i) => i % 2 === 0), zs = ring.filter((_, i) => i % 2);
  const L = linesOf([Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)], axes, +step).slice(+a, +b), done = [];
  for (const l of L) { const r = await page.evaluate(l => window.__sweep.line(l), { ...l, ride: how === 'ride' }); done.push(r); fs.writeFileSync(out, JSON.stringify(done)); console.log(`${l.axis} ${l.c}: ${r.m.toFixed(0)} m, ${r.passes.length} through, ${r.stops.length} stops`); }
  console.log(`${how}: ` + say(tally(done))); console.log('page errors:', logs.length, logs.slice(0, 3).join(' | ')); await browser.close(); console.log('SWEEP DONE');
}
