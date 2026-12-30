/* What goes by in the streets of a city, for city.js: motorbikes above all, bicycles, cars, buses; and the motorbikes that stand in rows before the shops.

     const t = await traffic(C, base, { ahead })  →  { add(T), drop(T), tick(dt, x, z), stats }; into C.things with it

   The ways of the squares are cut where they meet and joined across the squares' edges (net). Whoever drives follows them on the right, in the file he
   likes, takes a street at each junction, keeps clear of the others and of the one who walks there (driving). ahead(x, z, heading) → { state, d } or null:
   the light before him and how far it still is to its line (street.js); without it whoever has waited longest at a junction goes next. As many of them as there
   may be are kept round the walker, by the hour and the kind of street; they come and go beyond ninety metres.

   All shapes (data/city/make/bikes.py) are drawn in one go: they are cut in lots of 16 quads whose corners lie in a texture; what is drawn is a list of
   (lot, whose), where each one is and how he looks stands in a second texture. A second go lays the shade and the lamps' light on the ground, and the lamps' glow. */
import * as THREE from 'three';
import { take } from '../ahead.js';
import { kerbs } from './foot.js';

const TS = 200, GROUND = -13.4, MAX = 420;
const BIKE = 0, CYCLE = 1, CAR = 2, BUS = 3;

/** how far the two middle points of a bend lie from its ends: from (px, pz) going (dx, dz) to (qx, qz) going (hx, hz) */
const reach = [0, 0];
function bezier(px, pz, dx, dz, qx, qz, hx, hz) {
  const rx = qx - px, rz = qz - pz, sn = dx * hz - dz * hx, cs = dx * hx + dz * hz, L = Math.hypot(rx, rz); reach[0] = reach[1] = L * (cs < -0.9 ? 0.667 : 0.36);
  if (cs >= -0.9 && Math.abs(sn) > 0.2) { const u = (rx * hz - rz * hx) / sn, v = -(dx * rz - dz * rx) / sn; if (u > 0.2 && v < -0.2) { const t = Math.acos(Math.max(-1, Math.min(1, cs))), k = 4 / 3 * Math.tan(t / 4) / Math.tan(t / 2); reach[0] = Math.min(u * k, L); reach[1] = Math.min(-v * k, L); } }
  return reach;
}

/** the bend out of the arm A (from the place a across it) into the arm B (to the place b), turned as R would like it → bow: how far before A's end it begins, how far after B's start it ends, how fast it may be gone */
const bow = [0, 0, 0];
function swing(A, B, a, b, R, W) {
  const dx = -A.hx, dz = -A.hz, sn = dx * B.hz - dz * B.hx, cs = dx * B.hx + dz * B.hz, La = A.e.L, Lb = B.e.L, rx = B.x - B.hz * b - A.x + dz * a, rz = B.z + B.hx * b - A.z - dx * a;
  if (cs > 0.94) { bow[0] = Math.min(4, 0.4 * La); bow[1] = Math.min(4, 0.4 * Lb); bow[2] = 99; return; }
  if (cs < -0.9) { bow[0] = Math.min(0.5, 0.4 * La); bow[1] = Math.min(0.5, 0.4 * Lb); bow[2] = Math.sqrt(1.9 * Math.max(1.5, Math.hypot(rx, rz) / 2)); return; }
  const u = (rx * B.hz - rz * B.hx) / sn, v = -(dx * rz - dz * rx) / sn, tan = Math.sqrt((1 - cs) / (1 + cs)); let t = R * (sn < 0 ? 1.7 : 1) * tan; if (sn > 0) t = Math.min(t, (Math.min(A.e.w - a, B.e.w - b) - W * 0.5 + (A.e.k < 3 && B.e.k < 3 ? 1.3 : 0)) / 0.3);
  t = Math.max(u, -v, 0.6, Math.min(t, u + 0.46 * La, 0.46 * Lb - v)); bow[0] = Math.min(0.48 * La, Math.max(0, t - u)); bow[1] = Math.min(0.48 * Lb, Math.max(0, v + t)); bow[2] = Math.sqrt(2 * t / tan);
}

/* ── the net: each square's ways cut where they meet, and joined to its neighbours' at the square's edge ──
   A node has arms: { e, d, x, z, hx, hz }: the edge that leaves it there, which way along it (0: as its points run), where that edge ends and the way it leaves.
   Nodes that lie close together are one. An edge knows its kind (0 big, 1 middling, 2 small, 3 alley), half its width, whether it is one-way (then along its points). */
function net(under = () => false) {
  const squares = new Map(), rim = new Map(); let ids = 0;
  const root = n => { while (n.into) n = n.into; return n; }, spot = (a, b) => a * 65537 + b;
  function rimNode(x, z) { const a = Math.round(x * 2), b = Math.round(z * 2); for (let u = -1; u < 2; u++) for (let v = -1; v < 2; v++) { const n = rim.get(spot(a + u, b + v)); if (n && Math.hypot(n.x - x, n.z - z) < 0.6) return root(n.node); } return null; }
  /** points → what is needed to go along them: bends eased, metres run, which way is right there (longer at a bend, so that what runs beside it keeps its distance), how fast each point may be passed */
  function line(P) {
    const Q = [P[0], P[1]];
    for (let i = 2; i + 3 < P.length; i += 2) {
      const ax = P[i] - P[i - 2], az = P[i + 1] - P[i - 1], bx = P[i + 2] - P[i], bz = P[i + 3] - P[i + 1], la = Math.hypot(ax, az), lb = Math.hypot(bx, bz), c = (ax * bx + az * bz) / (la * lb); if (c > 0.9975) { Q.push(P[i], P[i + 1]); continue; }
      const t = Math.min(6, la * 0.45, lb * 0.45), x0 = P[i] - ax / la * t, z0 = P[i + 1] - az / la * t, x1 = P[i] + bx / lb * t, z1 = P[i + 1] + bz / lb * t, m = c > 0.9 ? 3 : 5;
      for (let k = 0; k <= m; k++) { const u = k / m, a = (1 - u) * (1 - u), b = 2 * u * (1 - u), g = u * u; Q.push(a * x0 + b * P[i] + g * x1, a * z0 + b * P[i + 1] + g * z1); }
    }
    Q.push(P[P.length - 2], P[P.length - 1]); const n = Q.length / 2, X = new Float64Array(n), Z = new Float64Array(n), S = new Float64Array(n), NX = new Float32Array(n), NZ = new Float32Array(n), V = new Float32Array(n).fill(99); let s = 0, slow = false;
    for (let i = 0; i < n; i++) { X[i] = Q[2 * i]; Z[i] = Q[2 * i + 1]; if (i) s += Math.hypot(X[i] - X[i - 1], Z[i] - Z[i - 1]); S[i] = s; }
    for (let i = 0; i < n; i++) {
      const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1), l0 = Math.hypot(X[i] - X[a], Z[i] - Z[a]) || 1, l1 = Math.hypot(X[b] - X[i], Z[b] - Z[i]) || 1, tx = (X[i] - X[a]) / l0 + (X[b] - X[i]) / l1, tz = (Z[i] - Z[a]) / l0 + (Z[b] - Z[i]) / l1, l = Math.hypot(tx, tz) || 1, k = i && i < n - 1 ? Math.min(1.4, 2 / l) : 1; NX[i] = -tz / l * k; NZ[i] = tx / l * k;
      if (i && i < n - 1) { const turn = Math.acos(Math.min(1, Math.max(-1, l * l / 2 - 1))); if (turn > 0.03) { V[i] = Math.sqrt(2.2 * Math.min(l0, l1) / turn); if (V[i] < 9) slow = true; } }
    }
    return { n, X, Z, S, NX, NZ, V, slow, L: s, mx: (X[0] + X[n - 1]) / 2, mz: (Z[0] + Z[n - 1]) / 2 };
  }
  const steps = q => { const o = [q[0], q[1]]; for (let i = 2; i < q.length; i += 2) { const dx = q[i] - q[i - 2], dz = q[i + 1] - q[i - 1], m = Math.ceil(Math.hypot(dx, dz) / 10); for (let k = 1; k <= m; k++) o.push(q[i - 2] + dx * k / m, q[i - 1] + dz * k / m); } return o; };
  /** the two roadways of a street may come so near each other that they share the ground: how far to the left each may go there (half way to the other) */
  function parted(e, f) {
    if (!e.one || !f.one || e === f || Math.hypot(e.mx - f.mx, e.mz - f.mz) > (e.L + f.L) / 2 + 20) return;
    for (let i = 0; i < e.n; i++) {
      const x = e.X[i], z = e.Z[i], a = Math.max(0, i - 1), b = Math.min(e.n - 1, i + 1), dx = e.X[b] - e.X[a], dz = e.Z[b] - e.Z[a], l = Math.hypot(dx, dz) || 1; let d = 1e9;
      for (let k = 0; k + 1 < f.n; k++) { const ax = f.X[k], az = f.Z[k], ux = f.X[k + 1] - ax, uz = f.Z[k + 1] - az, m = Math.hypot(ux, uz) || 1; if ((ux * dx + uz * dz) / (m * l) > -0.6) continue; const t = Math.max(0, Math.min(1, ((x - ax) * ux + (z - az) * uz) / (m * m))), rx = ax + ux * t - x, rz = az + uz * t - z; if ((rz * dx - rx * dz) / l < 0.3) d = Math.min(d, Math.hypot(rx, rz)); }
      if (d < e.w + f.w) e.LL[i] = Math.min(e.LL[i], Math.max(0, d * e.w / (e.w + f.w) - 0.2));
    }
  }
  /** a way's edge: its points, and how far to either side one may go on it (RR: to the right, going along it and coming back, then from where, if a narrow divider runs along its middle; LL: to the left on a one-way roadway; tight: its breadth where it is narrowest) */
  function strand(T, o, q) {
    const W = T.road || T.walk, own = l => (W ? kerbs(W, T.hole, l.X.map(v => v - T.i * TS), l.Z.map(v => v - T.j * TS), l.n, o.w) : [o.w, o.w, 0, 0].map(v => new Float32Array(l.n).fill(v))); let l = line(o.one ? steps(q) : q), R = own(l);
    if (!o.one && (R[0].some(v => v < o.w) || R[1].some(v => v < o.w) || R[2].some(Boolean) || R[3].some(Boolean))) { l = line(steps(q)); R = own(l); }             // (narrower at one place than the map has it: known in steps of ten metres there, so that the rest of the street keeps its breadth)
    let tight = 2 * o.w; for (let i = 0; i < l.n; i++) tight = Math.min(tight, R[0][i] - R[2][i] + (R[2][i] ? 0 : R[1][i])); return Object.assign(l, { RR: R, LL: R[1].slice(), tight });
  }
  function cut(T) {
    const ox = T.i * TS, oz = T.j * TS, W = [], P = [];
    for (const [bits, w, name, q] of T.ways) {
      const k = bits & 3; if ((bits & 24 && !(bits & 16 && under())) || q.length < 4 || (k === 3 && w < 0.95)) continue; const p = Float64Array.from(q, (v, i) => v + (i % 2 ? oz : ox)), S = new Float64Array(p.length / 2); for (let i = 1; i < S.length; i++) S[i] = S[i - 1] + Math.hypot(p[2 * i] - p[2 * i - 2], p[2 * i + 1] - p[2 * i - 1]);
      const o = { k, w, one: !!(bits & 4), name, p, S, L: S[S.length - 1], at: [] }; if (o.L > 0.4) W.push(o);
    }
    const mark = (o, s, x, z) => { const q = { s, x, z, c: null }; o.at.push(q); P.push(q); };
    for (const o of W) { const n = o.p.length; mark(o, 0, o.p[0], o.p[1]); mark(o, o.L, o.p[n - 2], o.p[n - 1]); }
    // where two of them cross, and where one ends upon another
    const NEAR = 1.3, foot = (o, e, v, i) => { const x = o.p[e], z = o.p[e + 1], ax = v.p[2 * i], az = v.p[2 * i + 1], bx = v.p[2 * i + 2] - ax, bz = v.p[2 * i + 3] - az, l = Math.hypot(bx, bz), t = Math.max(0, Math.min(1, ((x - ax) * bx + (z - az) * bz) / (l * l || 1))); if (Math.hypot(x - ax - bx * t, z - az - bz * t) < NEAR) mark(v, v.S[i] + t * l, ax + bx * t, az + bz * t); };
    for (let a = 0; a < W.length; a++) for (let b = a + 1; b < W.length; b++) {
      const u = W[a], v = W[b], nu = u.S.length - 1, nv = v.S.length - 1;
      for (let i = 0; i < nu; i++) {
        const ax = u.p[2 * i], az = u.p[2 * i + 1], bx = u.p[2 * i + 2], bz = u.p[2 * i + 3], x0 = Math.min(ax, bx) - NEAR, x1 = Math.max(ax, bx) + NEAR, z0 = Math.min(az, bz) - NEAR, z1 = Math.max(az, bz) + NEAR;
        for (let j = 0; j < nv; j++) {
          const cx = v.p[2 * j], cz = v.p[2 * j + 1], dx = v.p[2 * j + 2], dz = v.p[2 * j + 3]; if (Math.max(cx, dx) < x0 || Math.min(cx, dx) > x1 || Math.max(cz, dz) < z0 || Math.min(cz, dz) > z1) continue;
          const ux = bx - ax, uz = bz - az, vx = dx - cx, vz = dz - cz, det = ux * vz - uz * vx; if (Math.abs(det) > 1e-6) { const s = ((cx - ax) * vz - (cz - az) * vx) / det, t = ((cx - ax) * uz - (cz - az) * ux) / det; if (s >= 0 && s <= 1 && t >= 0 && t <= 1) { mark(u, u.S[i] + s * (u.S[i + 1] - u.S[i]), ax + ux * s, az + uz * s); mark(v, v.S[j] + t * (v.S[j + 1] - v.S[j]), cx + vx * t, cz + vz * t); continue; } }
          if (i === 0) foot(u, 0, v, j); if (i === nu - 1) foot(u, 2 * nu, v, j); if (j === 0) foot(v, 0, u, i); if (j === nv - 1) foot(v, 2 * nv, u, i);
        }
      }
    }
    // spots that lie together are one node; one on the square's edge is the neighbour's too
    const nodes = [], edges = [], edge = v => Math.abs(v) < 0.06 || Math.abs(v - TS) < 0.06;
    for (const q of P) {
      if (q.c) continue; const g = [q]; q.c = g; for (let k = 0; k < g.length; k++) for (const r of P) if (!r.c && Math.abs(r.x - g[k].x) < 1.6 && Math.abs(r.z - g[k].z) < 1.6 && Math.hypot(r.x - g[k].x, r.z - g[k].z) < 1.6) { r.c = g; g.push(r); }
      let x = 0, z = 0, n = null; const out = g.filter(r => edge(r.x - ox) || edge(r.z - oz)); for (const r of g) { x += r.x / g.length; z += r.z / g.length; } for (const r of out) n = n || rimNode(r.x, r.z); n = n || { id: ++ids, x, z, arms: [], into: null, m: 0 }; for (const r of out) rim.set(spot(Math.round(r.x * 2), Math.round(r.z * 2)), { node: n, x: r.x, z: r.z }); g.node = n; nodes.push(n);
    }
    for (const o of W) { o.at.sort((a, b) => a.s - b.s); for (let k = 0; k + 1 < o.at.length; k++) { const a = o.at[k], b = o.at[k + 1]; if (a.c === b.c || b.s - a.s < 0.3) continue; const q = [a.x, a.z]; for (let i = 0; i < o.S.length; i++) if (o.S[i] > a.s + 0.05 && o.S[i] < b.s - 0.05) q.push(o.p[2 * i], o.p[2 * i + 1]); q.push(b.x, b.z); const l = strand(T, o, q); edges.push(Object.assign(l, { id: ++ids, k: o.k, w: o.w, one: o.one, name: o.name, a: a.c.node, b: b.c.node, T, gone: false, no: new Uint8Array(6) })); } }
    return { nodes, edges };
  }
  /* an alley the houses stand in is no way through */
  function shut(T, e) { let run = 0; for (let s = 1; s < e.L - 1; s += 0.5) { let k = 0; while (k < e.n - 2 && e.S[k + 1] < s) k++; const f = (s - e.S[k]) / (e.S[k + 1] - e.S[k]), c = Math.floor((e.X[k] + (e.X[k + 1] - e.X[k]) * f - T.i * TS) * 2), r = Math.floor((e.Z[k] + (e.Z[k + 1] - e.Z[k]) * f - T.j * TS) * 2); run = (T.road || T.walk)[Math.min(399, Math.max(0, r)) * 400 + Math.min(399, Math.max(0, c))] ? 0 : run + 1; if (run > 3) return true; } return false; }
  const arm = (e, d) => { const i = d ? e.n - 1 : 0, j = d ? e.n - 2 : 1, x = e.X[i], z = e.Z[i], l = Math.hypot(e.X[j] - x, e.Z[j] - z) || 1; return { e, d, x, z, hx: (e.X[j] - x) / l, hz: (e.Z[j] - z) / l, r: 0, seen: -9, red: false, line: 0 }; };
  function off(e) { e.gone = true; for (const n of [e.a, e.b]) { const k = n.arms.findIndex(m => m.e === e); if (k >= 0) n.arms.splice(k, 1); n.m = 0; } }
  function merge(a, b) { b.into = a; for (const m of b.arms) { if (m.d) m.e.b = a; else m.e.a = a; a.arms.push(m); } b.arms = []; a.m = b.m = 0; for (const m of a.arms.slice()) if (m.e.a === m.e.b && m.e.L < 45) off(m.e); }
  /** the two roadways of one street, crossed by another: one junction. And what lies nearer than a few steps */
  function gather(n) {
    for (let again = true; again;) {
      again = false;
      for (const m of n.arms) {
        let e = m.e, d = m.d, v = d ? e.a : e.b, L = e.L; const chain = [v], run = [e]; if (v === n) continue;
        while (v.arms.length === 2 && L < 45) { const q = v.arms[0].e === e ? v.arms[1] : v.arms[0]; e = q.e; d = q.d; v = d ? e.a : e.b; L += e.L; chain.push(v); run.push(e); if (v === n) break; }
        if (v === n && L < 60) { for (const q of run) off(q); again = true; break; }
        if (v === n || v.arms.length < 3 || n.arms.length < 3) continue; const street = u => { let w = 0; for (const q of u.arms) if (q.e.one && q.e.k < 2 && q.e !== m.e && q.e !== e) w = Math.max(w, q.e.w); return w; }, a = street(n), b = street(v);
        const hold = (u, q, f) => { let r = 0; const g = q.d ? f.n - 1 : 0, x = f.X[g], z = f.Z[g]; for (const w of u.arms) { if (w.e === f || Math.hypot(w.x - x, w.z - z) > w.e.w + 3) continue; const s = Math.abs(q.hx * w.hz - q.hz * w.hx); if (s > 0.35) r = Math.max(r, w.e.w / s + 0.5); } return r; }, back = v.arms.find(q => q.e === e && q.d !== d);
        const need = n.m && v.m ? Math.max(m.r, hold(n, m, m.e)) + Math.max(back.r, hold(v, back, e)) : hold(n, m, m.e) + hold(v, back, e);
        if (L < 3.5 || L - need < (e.k < 2 ? 5.5 : 2.4) || (a && b && !m.e.one === !e.one && L - a - b < 15)) { for (const c of chain) if (c !== n && !c.into) merge(n, c); again = true; break; }
      }
    }
  }
  const floor = (x, z) => { const i = Math.floor(x / TS), j = Math.floor(z / TS), T = squares.get(i + '_' + j); return T ? (T.road || T.walk)[Math.floor((z - j * TS) * 2) * 400 + Math.floor((x - i * TS) * 2)] : 0; };
  /** a node made ready: its arms in turn, how far before it one waits, which ways through it cross */
  function knit(n) {
    const A = n.arms, m = A.length;
    for (const a of A) { let r = 0.5; for (const b of A) { if (b === a || Math.hypot(b.x - a.x, b.z - a.z) > b.e.w + 3) continue; const s = Math.abs(a.hx * b.hz - a.hz * b.hx); if (s > 0.35) r = Math.max(r, b.e.w / s + 0.5); } a.r = Math.min(r, a.e.L * 0.45); }
    const M = m * m, may = (i, j) => i !== j && !(A[i].e.one && A[i].d === 0) && !(A[j].e.one && A[j].d === 1), aside = (i, j) => (A[j].x - A[i].x) * A[i].hz - (A[j].z - A[i].z) * A[i].hx, on = (i, j) => A[i].hx * A[j].hx + A[i].hz * A[j].hz < -0.8;
    // (straight on there is one way: not over into the roadway that runs beside this one)
    // (and nobody turns back on himself where there is another way on)
    const back = (i, j) => A[i].hx * A[j].hx + A[i].hz * A[j].hz > 0.7, ahead = A.map((a, i) => A.some((b, k) => may(i, k) && !back(i, k)));
    const can = (i, j) => { if (!may(i, j) || (ahead[i] && back(i, j))) return false; if (!on(i, j)) return true; const d = Math.abs(aside(i, j)); if (d < A[i].e.w + 1) return true; for (let k = 0; k < m; k++) if (k !== j && may(i, k) && on(i, k) && Math.abs(aside(i, k)) < d) return false; return true; };
    /* which part of the street each way through takes, from its left (0) to its right (1), before the node (a0…a1) and after it (b0…b1): great streets that part or join lie side by side, so that
       nobody has to cross his neighbour's way; who turns off keeps to that side */
    n.a0 = new Float32Array(M); n.a1 = new Float32Array(M).fill(1); n.b0 = new Float32Array(M); n.b1 = new Float32Array(M).fill(1); const wide = a => (a.e.one ? 2 : 1) * a.e.w, list = [];
    const parts = (o, p0, p1) => { o.sort((p, q) => p[1] - q[1]); let t = 0, c = 0; for (const q of o) t += q[2]; for (const q of o) { p0[q[0]] = c / t; c += q[2]; p1[q[0]] = c / t; } };
    for (let i = 0; i < m; i++) { list.length = 0; for (let j = 0; j < m; j++) { if (!can(i, j)) continue; const dx = -A[i].hx, dz = -A[i].hz, cs = dx * A[j].hx + dz * A[j].hz, sn = dx * A[j].hz - dz * A[j].hx, q = i * m + j, w = wide(A[i]); if (cs > 0.5 && A[j].e.k < 2 && A[i].e.k < 2) list.push([q, Math.atan2(sn, cs), wide(A[j])]); else if (cs < 0.86) { const s = Math.min(1, (A[j].e.k < 2 && A[i].e.k < 2 ? 3 : 1.4) / w); if (sn > 0) n.a0[q] = 1 - s; else n.a1[q] = s; } } if (list.length > 1) parts(list, n.a0, n.a1); }
    for (let j = 0; j < m; j++) { list.length = 0; for (let i = 0; i < m; i++) { if (!can(i, j)) continue; const dx = -A[i].hx, dz = -A[i].hz, cs = dx * A[j].hx + dz * A[j].hz, sn = dx * A[j].hz - dz * A[j].hx, q = i * m + j, w = wide(A[j]), x = A[i].x + 12 * A[i].hx - A[j].x, z = A[i].z + 12 * A[i].hz - A[j].z; if (cs > 0.5 && A[j].e.k < 2 && A[i].e.k < 2) list.push([q, z * A[j].hx - x * A[j].hz, wide(A[i])]); else if (cs < 0.86) { const s = Math.min(1, (A[j].e.k < 2 && A[i].e.k < 2 ? 3.5 : 1.6) / w); if (sn > 0) n.b0[q] = 1 - s; else n.b1[q] = s; } } if (list.length > 1) parts(list, n.b0, n.b1); }
    // the course of each way, along its left border and its right; two that cut each other are not gone at the same time
    n.cross = new Uint8Array(M * M); n.cnt = new Int16Array(M); n.wait = new Float64Array(M); n.seen = new Float64Array(M); n.last = new Float64Array(M).fill(-9); n.from = new Float64Array(M); n.rank = new Uint8Array(M); n.hard = new Uint8Array(M); n.off = new Uint8Array(M); n.any = false; for (let i = 0; i < m; i++) for (let j = 0; j < m; j++) if (may(i, j) && !can(i, j)) n.off[i * m + j] = 2; const ways = [];
    const across = (a, f, d) => { const k = a.d ? a.e.n - 1 : 0, w = a.e.RR[d][k] - 0.3, l = Math.min(w, a.e.one ? 0.3 - a.e.LL[k] : 0.4); return l + (w - l) * f; };      // (d: which way along its edge he goes)
    for (let i = 0; i < m; i++) for (let j = 0; j < m; j++) {
      const q = i * m + j, c = A[i].hx * A[j].hx + A[i].hz * A[j].hz; n.rank[q] = A[i].e.k * 2 + (c > -0.6 ? 1 : 0) + (c > -0.6 && A[i].hx * A[j].hz - A[i].hz * A[j].hx < 0 ? 1 : 0); if (!can(i, j) || m < 3) continue; const o = { i, j, q, main: A[i].e.k < 2 && A[j].e.k < 2 && c < -0.6 ? 1 + (A[i].e.k === 0) : 0, L: [] };
      for (const f of [0, 1]) {
        const a = across(A[i], f ? n.a1[q] : n.a0[q], A[i].d ^ 1), b = across(A[j], f ? n.b1[q] : n.b0[q], A[j].d); swing(A[i], A[j], a, b, 4.2, 0.6); if (!n.off[q]) A[i].r = Math.max(A[i].r, bow[0]); const dx = -A[i].hx, dz = -A[i].hz, hx = A[j].hx, hz = A[j].hz, px = A[i].x - dz * a - dx * bow[0], pz = A[i].z + dx * a - dz * bow[0], qx = A[j].x - hz * b + hx * bow[1], qz = A[j].z + hx * b + hz * bow[1], k = bezier(px, pz, dx, dz, qx, qz, hx, hz), l = [], r0 = Math.min(0.5 * A[i].e.L, A[i].r + 2) - bow[0], r1 = Math.min(0.5 * A[j].e.L, A[j].r + 2) - bow[1]; if (r0 > 0) l.push(px - dx * r0, pz - dz * r0);
        for (let t = 0; t <= 8; t++) { const u = t / 8, v = 1 - u, b0 = v * v * v, b1 = 3 * v * v * u, b2 = 3 * v * u * u, b3 = u * u * u; l.push(b0 * px + b1 * (px + dx * k[0]) + b2 * (qx - hx * k[1]) + b3 * qx, b0 * pz + b1 * (pz + dz * k[0]) + b2 * (qz - hz * k[1]) + b3 * qz); } if (r1 > 0) l.push(qx + hx * r1, qz + hz * r1); o.L.push(l);
      } let c2 = 0; for (const l of o.L) for (let t = 2; t < l.length - 2; t += 2) { const v = floor(l[t], l[t + 1]); if (v > 1) c2++; } if (c2 > 2) n.off[q] = 1; ways.push(o);
    }
    const cuts = (a, b) => { for (let i = 0; i + 3 < a.length; i += 2) for (let j = 0; j + 3 < b.length; j += 2) { const ux = a[i + 2] - a[i], uz = a[i + 3] - a[i + 1], vx = b[j + 2] - b[j], vz = b[j + 3] - b[j + 1], det = ux * vz - uz * vx; if (Math.abs(det) < 1e-9) continue; const wx = b[j] - a[i], wz = b[j + 1] - a[i + 1], s = (wx * vz - wz * vx) / det, t = (wx * uz - wz * ux) / det; if (s >= 0 && s <= 1 && t >= 0 && t <= 1) return true; } return false; };
    for (let i = 0; i < m; i++) { const a = A[i]; if (a.e.one && a.d === 0) continue; let r = a.r; for (const o of ways) { if (o.i === i || o.j === i || n.off[o.q]) continue; for (const l of o.L) for (let t = 0; t + 3 < l.length; t += 2) { const k = Math.ceil(Math.hypot(l[t + 2] - l[t], l[t + 3] - l[t + 1])); for (let u = 0; u < k; u++) { const x = l[t] + (l[t + 2] - l[t]) * u / k - a.x, z = l[t + 1] + (l[t + 3] - l[t + 1]) * u / k - a.z, s = x * a.hx + z * a.hz; if (s > r - 0.6 && s < 40 && Math.abs(z * a.hx - x * a.hz) < a.e.w) r = s + 0.6; } } } a.r = r; }
    for (const a of ways) for (const b of ways) { if (b.q <= a.q || a.i === b.i) continue; if (a.j === b.j ? A[a.i].e.k > 1 || A[b.i].e.k > 1 || Math.min(n.b1[a.q], n.b1[b.q]) - Math.max(n.b0[a.q], n.b0[b.q]) < 0.05 : !(cuts(a.L[0], b.L[0]) || cuts(a.L[0], b.L[1]) || cuts(a.L[1], b.L[0]) || cuts(a.L[1], b.L[1]))) continue; n.cross[a.q * M + b.q] = n.cross[b.q * M + a.q] = 1; n.any = true; n.hard[a.q] = Math.max(n.hard[a.q], b.main); n.hard[b.q] = Math.max(n.hard[b.q], a.main); }
    n.m = m;
  }
  /** ways that lead nowhere: found from the ends back (no[0], no[1]: for a car going so along it; no[2], no[3]: for a bus; no[4], no[5]: for all: it ends there, or where the city's ground ends) */
  const fits = [e => e.w >= 2.4 && e.k < 3 && e.tight > 2.3, e => e.w >= 3.6 && e.k < 2 && e.tight > 3.2, () => true];
  /* streets given to those on foot: the ring of ground closed to wheels, [x, z, …], or null */
  let closed = null; const within = (r, x, z) => { let c = false; for (let i = 0, j = r.length - 2; i < r.length; j = i, i += 2) if ((r[i + 1] > z) !== (r[j + 1] > z) && x < (r[j] - r[i]) * (z - r[i + 1]) / (r[j + 1] - r[i + 1]) + r[i]) c = !c; return c; };
  let stale = false;                                                             // (a square went, or made way for another: what was a dead end beside it need be none any longer, and that is said nowhere but by looking at them all again)
  function prune(E) {
    const Q = E.slice(); while (Q.length) { const e = Q.pop(); if (e.gone) continue; for (let c = 0; c < 3; c++) for (let d = 0; d < 2; d++) { const q = 2 * c + d; if (e.no[q]) continue; const n = d ? e.a : e.b; let ok = fits[c](e) && !e.shut && !(d && e.one); if (ok && !n.open) { ok = false; for (const m of n.arms) if (m.e !== e && !(m.d && m.e.one) && !m.e.no[2 * c + m.d]) { ok = true; break; } } if (!ok) { e.no[q] = 1; for (const m of (d ? e.b : e.a).arms) if (m.e !== e) Q.push(m.e); } } }
  }
  return {
    squares,
    add(T) {
      const q = cut(T), touched = new Set(q.nodes); T.net = q; squares.set(T.i + '_' + T.j, T); q.edges = q.edges.filter(e => !(e.k === 3 && shut(T, e)));
      for (const e of q.edges) { e.a = root(e.a); e.b = root(e.b); e.a.arms.push(arm(e, 0)); e.b.arms.push(arm(e, 1)); e.a.m = e.b.m = 0; }
      for (let u = -1; u < 2; u++) for (let v = -1; v < 2; v++) { const N = squares.get((T.i + u) + '_' + (T.j + v)); if (N) for (const e of q.edges) if (e.one) for (const f of N.net.edges) if (f.one && !f.gone) { parted(e, f); if (N !== T) parted(f, e); } }
      for (const n of q.nodes) if (!n.into) gather(n);
      // an end at the edge of a square that is not there yet leads on (at a corner any of the four; and the last bit of a way may have gone into its node)
      const E = new Set(q.edges); for (const n0 of touched) { const n = root(n0); if (!n.arms.length) continue; n.open = false; for (const a of n.arms) { E.add(a.e); if (n.arms.length === 1) for (const x of [a.x - 1.7, a.x + 1.7]) for (const z of [a.z - 1.7, a.z + 1.7]) if (!squares.has(Math.floor(x / TS) + '_' + Math.floor(z / TS))) n.open = true; } }
      for (let turn = 0; turn < 3; turn++) { let same = true; const N = new Set(); for (const n0 of touched) { const n = root(n0); if (n.arms.length) N.add(n); } for (const n of N) if (!n.into && !n.m) { knit(n); same = false; } if (same) break; for (const n of N) if (!n.into && n.arms.length > 2) gather(n); }
      if (closed) for (const e of q.edges) e.shut = within(closed, e.mx, e.mz);
      if (stale) { stale = false; E.clear(); for (const N of squares.values()) for (const e of N.net.edges) { e.no.fill(0); E.add(e); } } prune([...E]);
    },
    /** closes the ground within a ring to all that drives (null: opens it again): what leads only there leads nowhere */
    close(r) { closed = r; const E = []; for (const T of squares.values()) for (const e of T.net.edges) { e.shut = !!r && within(r, e.mx, e.mz); e.no.fill(0); E.push(e); } prune(E); },
    /** is that point on ground closed to wheels */
    closed: (x, z) => !!closed && within(closed, x, z),
    drop(T) { const q = T.net; if (!q) return; stale = true; if (squares.get(T.i + '_' + T.j) === T) squares.delete(T.i + '_' + T.j); const at = new Set(); for (const e of q.edges) if (!e.gone) { at.add(e.a); at.add(e.b); off(e); } for (const n of at) if (n.arms.length) { n.open = n.arms.length === 1; knit(n); } T.net = null; for (const [k, r] of rim) if (!root(r.node).arms.length) rim.delete(k); },
  };
}

/* ── the driving ── */
const PACE = [1, 0.92, 0.72, 0.42];                                              // how fast one goes in a street of each kind, of what he likes to go
const CROWD = { sang: [0.030, 0.028, 0.013, 0.0032], chieu: [0.040, 0.036, 0.017, 0.0042], toi: [0.014, 0.012, 0.006, 0.0016] };   // vehicles a square metre of roadway
const MIX = [[0.85, 0.022, 0.115, 0.013], [0.875, 0.035, 0.085, 0.005], [0.9, 0.06, 0.04, 0], [0.93, 0.07, 0, 0]];                 // how many of each sort, by the street's kind
/* what of that the years change (a street has more or fewer of a sort than in 2013 by these shares, straight lines between): [motorbikes, bicycles, cars, buses], scooters among the motorbikes, how many there are in all.
   Hà Nội's own count of how people went about (HAIDEP, JICA 2007) has bicycles at 73 in a hundred trips in 1995 and 25 in 2005, motorbikes at 20 and 63, cars at 4 in 2005; 1996 and 2000 lie between them, 2018 is guessed off the pictures (traffic at Văn Miếu, 10/2018) */
const YEARS = [[1996, [0.36, 21, 0.22, 0.4], 0.03, 0.50], [2000, [0.62, 14, 0.42, 0.5], 0.10, 0.62], [2005, [0.80, 7, 0.55, 1], 0.30, 0.82], [2009, [0.94, 2.6, 0.85, 1], 0.75, 0.95], [2013, [1, 1, 1, 1], 1, 1], [2018, [0.95, 0.5, 1.75, 1], 1.5, 1.08]];
/** a helmet on every head: the law of 15/12/2007 */
const HELMETS = '2007-12-15';
function habits(day) {
  const y = day ? +day.slice(0, 4) + (+day.slice(5, 7) || 6) / 12 : 2013.45, i = Math.max(0, Math.min(YEARS.length - 2, YEARS.filter(q => q[0] <= y).length - 1)), a = YEARS[i], b = YEARS[i + 1], f = Math.max(0, Math.min(1, (y - a[0]) / (b[0] - a[0]))), at = (p, q) => p + (q - p) * f, sorts = a[1].map((v, k) => at(v, b[1][k]));
  return { mix: MIX.map(m => { const q = m.map((v, k) => v * sorts[k]), t = q.reduce((u, v) => u + v, 0); return q.map(v => v / t); }), scooters: at(a[2], b[2]), crowd: at(a[3], b[3]), bare: !!day && day < HELMETS };
}
// half its length, half its width; its outline is two boxes, one as long and so much narrower, one as wide and so much shorter; the front axle before its middle; from axle to axle
const BODY = [[0.93, 0.34, 0.14, 0.50, 0.62, 1.24], [0.90, 0.29, 0.12, 0.45, 0.55, 1.08], [2.2, 0.86, 0.62, 1.8, 1.36, 2.6], [4.8, 1.24, 1.0, 4.5, 2.75, 4.7]];
const ACC = [2.1, 0.9, 1.7, 1.0], TURN = [4.2, 3.6, 6.2, 10];

function driving(C, G, light = null, sees = () => true, seed = 1) {
  const f32 = () => new Float32Array(MAX), f64 = () => new Float64Array(MAX), refs = () => Array(MAX).fill(null);
  const on = new Uint8Array(MAX), sort = new Uint8Array(MAX), D = new Uint8Array(MAX), M = new Uint8Array(MAX), hint = new Int16Array(MAX), E = refs(), next = refs();
  const X = f64(), Z = f64(), BX = f64(), BZ = f64(), HX = f64(), HZ = f64(), S = f64(), U = f64();     // the middle, the rear axle, the way it looks; how far along its street, along its bend (0…1)
  const V = f32(), O = f32(), OT = f32(), REL = f32(), V0 = f32(), LEAN = f32(), ROLL = f32(), STOOD = f32(), THRU = f32(), LOOK = f32(), PL = f32(), PW = f32(), FA = f32(), WB = f32();
  const CV = new Float64Array(MAX * 8), CL = f32(), CB = f32(), CS = f32(), CE = f32(), CR = f32(), SIDE = new Int8Array(MAX);   // the bend: its four points, length, the place across at its end, where it begins and ends, how fast it goes, left or right
  const UP = refs(), UQ = new Int16Array(MAX), IN = refs(), IQ = new Int16Array(MAX);                    // the junction it has been let into, the one it is leaving
  let r_ = seed * 7919 | 1; const rnd = () => { r_ ^= r_ << 13; r_ ^= r_ >>> 17; r_ ^= r_ << 5; return (r_ >>> 0) / 4294967296; };
  let clock = 0, px = 0, pz = 0, tx = 0, tz = 0, lo = 0, hi = 0, ex = 0, ez = 0, wvx = 0, wvz = 0, count = 0, far = 190, hour = null, due = 0, now = habits('');

  /* cells of 8 m round the eye: who is where */
  const CN = 72, CW = 8, head = new Int16Array(CN * CN), link = new Int16Array(MAX); let gx0 = 0, gz0 = 0;
  const cellOf = v => Math.max(0, Math.min(CN - 1, Math.floor(v / CW)));
  function cells() { gx0 = ex - CN * CW / 2; gz0 = ez - CN * CW / 2; head.fill(-1); for (let i = 0; i < MAX; i++) if (on[i]) { const c = cellOf(Z[i] - gz0) * CN + cellOf(X[i] - gx0); link[i] = head[c]; head[c] = i; } }

  /* where a point s metres along a street, o to the right of its middle, lies; and the way it goes there */
  function along(e, d, s, o, h) {
    const t = d ? e.L - s : s, T = e.S, n = e.n; let k = h < n - 1 ? h : 0; while (k < n - 2 && T[k + 1] < t) k++; while (k > 0 && T[k] > t) k--;
    const l = T[k + 1] - T[k], f = (t - T[k]) / l, a = Math.min(1, Math.max(0, f)), w = d ? -o : o; tx = (e.X[k + 1] - e.X[k]) / l; tz = (e.Z[k + 1] - e.Z[k]) / l;
    px = e.X[k] + tx * l * f + (e.NX[k] + (e.NX[k + 1] - e.NX[k]) * a) * w; pz = e.Z[k] + tz * l * f + (e.NZ[k] + (e.NZ[k + 1] - e.NZ[k]) * a) * w; if (d) { tx = -tx; tz = -tz; } return k;
  }
  function bend(i, u, o) {
    const c = 8 * i, v = 1 - u, a = v * v * v, b = 3 * v * v * u, g = 3 * v * u * u, h = u * u * u, a1 = 3 * v * v, b1 = 6 * v * u, g1 = 3 * u * u;
    px = a * CV[c] + b * CV[c + 2] + g * CV[c + 4] + h * CV[c + 6]; pz = a * CV[c + 1] + b * CV[c + 3] + g * CV[c + 5] + h * CV[c + 7]; tx = a1 * (CV[c + 2] - CV[c]) + b1 * (CV[c + 4] - CV[c + 2]) + g1 * (CV[c + 6] - CV[c + 4]); tz = a1 * (CV[c + 3] - CV[c + 1]) + b1 * (CV[c + 5] - CV[c + 3]) + g1 * (CV[c + 7] - CV[c + 5]);
    const l = Math.hypot(tx, tz) || 1; tx /= l; tz /= l; px -= tz * o; pz += tx * o;
  }
  /** between which places across a street one of that width goes, at its point k, along it (d 0) or back (1): on the right; the whole of a one-way; never over a kerb */
  function room(e, W, k, d) { const w = e.RR[d][k], b = e.RR[d + 2][k]; if (e.one) { lo = W + 0.25 - e.LL[k]; hi = w - W - 0.3; } else { lo = Math.min(W + 0.12, w * 0.5); hi = w - W - (e.k === 3 ? 0.14 : 0.28); } if (b) lo = b + W + 0.1; if (hi < lo) lo = hi = (lo + hi) / 2; }
  /** and how far over on the other half, where those come who go the other way */
  const yonder = (e, W, k, d) => (e.RR[d + 2][k] ? e.RR[d + 2][k] + W + 0.1 : -Math.max(0, e.RR[d ^ 1][k] - W - 0.28)), last = (e, d) => (d ? 0 : e.n - 1), first = (e, d) => (d ? e.n - 1 : 0);
  /** lo and hi of the part p0…p1 of it, for a body of that width */
  function part(e, W, k, d, p0, p1) { room(e, W, k, d); if (p0 === 0 && p1 === 1) return; const l = lo - W, w = hi + W - l; if (p0 > 0) lo = Math.min(hi, l + w * p0 + W + 0.12); if (p1 < 1) hi = Math.max(l + W, l + w * p1 - W - 0.12); if (hi < lo) lo = hi = (lo + hi) / 2; }
  /** the place across that i likes in a street: cars and buses their lane, all others anywhere */
  function liked(i, e, q, d) {
    const k = sort[i]; room(e, PW[i], q, d); if (k === BIKE) return lo + (hi - lo) * REL[i]; if (k === CYCLE) return hi - (hi - lo) * 0.25 * REL[i];
    const w = e.one ? e.LL[q] + e.RR[d][q] : e.RR[d][q], n = Math.max(1, Math.round(w / 3.6)), l = k === BUS ? n - 1 : Math.min(n - 1, Math.floor(REL[i] * n)); return Math.min(hi, Math.max(lo, (l + 0.5) * w / n - (e.one ? e.LL[q] : 0)));
  }

  /* ── at the end of a street: which way on ── */
  const odds = new Float32Array(32), late = k => (k > 1 ? 0.9 : 2), beside = (e, n, q, r) => Math.max(n.a0[q] - r, r - n.a1[q]) * (e.one ? 2 : 1) * e.w;   // (how many metres beside the part of the street from which one goes that way)
  function armIn(i) { const n = D[i] ? E[i].a : E[i].b, A = n.arms; for (let k = 0; k < A.length; k++) if (A[k].e === E[i] && A[k].d !== D[i]) return k; return -1; }
  const nowhere = k => (k === CAR ? 0 : k === BUS ? 2 : 4);                       // (where its column in an edge's `no` begins)
  function choose(i, r0 = -1) {
    const e = E[i], n = D[i] ? e.a : e.b, A = n.arms, a = armIn(i), k = sort[i], c = nowhere(k); let sum = 0; if (r0 < 0) next[i] = null; if (a < 0 || A.length > 32) return;
    const dx = -A[a].hx, dz = -A[a].hz;
    for (let q = 0; q < A.length; q++) {
      const m = A[q], f = m.e; odds[q] = 0; if (q === a || (f.one && m.d) || f.no[c + m.d] || (r0 >= 0 && beside(e, n, a * A.length + q, r0) > late(k))) continue; const cs = dx * m.hx + dz * m.hz, sn = dx * m.hz - dz * m.hx; if (k === BUS && cs < 0.5 && e.w < 5) continue;
      let w = (f.one ? 2 * f.w : f.w) * crowd[f.k] * PACE[f.k] * (cs > 0.8 ? 1 : cs < -0.45 ? 1e-4 : sn > 0 ? 0.5 : 0.3); if (f.name && f.name === e.name && cs > 0.3) w *= 4; if (e.k > 1 || f.k > 1) w *= [1, 0.25, 1e-8][n.hard[a * A.length + q]]; if (n.off[a * A.length + q]) w *= n.off[a * A.length + q] > 1 ? 1e-7 : 1e-3;
      odds[q] = w; sum += w;
    }
    if (sum <= 0) return; next[i] = null; let r = rnd() * sum; for (let q = 0; q < A.length; q++) { if (!odds[q]) continue; r -= odds[q]; if (r <= 0 || q === A.length - 1) { next[i] = A[q]; break; } } if (!next[i]) for (let q = 0; q < A.length; q++) if (odds[q]) next[i] = A[q];
    plan(i);
  }
  /** from the place a across this street to the one in the next: nobody crosses his neighbour's way */
  function over(i, a, n, m) {
    const e = E[i], f = m.e, g = WAY[i], W = PW[i]; part(e, W, last(e, D[i]), D[i], n.a0[g], n.a1[g]); const t = hi > lo ? Math.min(1, Math.max(0, (a - lo) / (hi - lo))) : 0.5; part(f, W, first(f, m.d), m.d, n.b0[g], n.b1[g]); return f.k === 3 ? Math.min(hi, Math.max(lo, f.w * 0.3)) : lo + (hi - lo) * t;
  }
  /** the bend from this street into the next: where it begins before the street's end (CS), where it ends in the next (CE), at which place across (CB), how fast it may be gone (CR) */
  function plan(i) {
    const e = E[i], d = D[i], m = next[i], f = m.e, j = d ? 0 : e.n - 1, q = d ? 1 : e.n - 2, l = Math.hypot(e.X[j] - e.X[q], e.Z[j] - e.Z[q]), dx = (e.X[j] - e.X[q]) / l, dz = (e.Z[j] - e.Z[q]) / l, sn = dx * m.hz - dz * m.hx, cs = dx * m.hx + dz * m.hz;
    const n = d ? e.a : e.b, g = armIn(i) * n.m + n.arms.indexOf(m), side = cs > 0.86 ? 0 : sn > 0 ? 1 : -1; SIDE[i] = side; WAY[i] = g; const a = aim(i, e, j);
    const b = CB[i] = over(i, a, n, m);
    swing(n.arms[armIn(i)], m, a, b, TURN[sort[i]], PW[i]); CS[i] = bow[0]; CE[i] = bow[1]; CR[i] = bow[2];
  }
  function build(i) {
    const m = next[i]; { const e = E[i], n = D[i] ? e.a : e.b, g = WAY[i]; room(e, PW[i], last(e, D[i]), D[i]); const l = lo - O[i], h = hi - O[i]; CB[i] = over(i, O[i], n, m); const f = m.e, straight = !SIDE[i] && !e.one && !f.one, far_ = yonder(f, PW[i], first(f, m.d), m.d); if (straight && l > 0) CB[i] = Math.max(far_, O[i]); BL[i] = Math.min(0, Math.max(l, lo - CB[i])); BH[i] = Math.max(0, Math.min(h, hi - CB[i])); BW[i] = straight ? Math.min(BL[i], Math.max(yonder(e, PW[i], last(e, D[i]), D[i]) - O[i], far_ - CB[i])) : SIDE[i] ? BL[i] - 1.6 : BL[i]; }
    along(E[i], D[i], S[i], O[i], hint[i]); curve(i, tx, tz);
  }
  function curve(i, dx, dz) {
    const m = next[i], c = 8 * i, ax = BX[i] + HX[i] * WB[i], az = BZ[i] + HZ[i] * WB[i]; along(m.e, m.d, CE[i], CB[i], m.d ? m.e.n - 2 : 0); const hx = tx, hz = tz, r = bezier(ax, az, dx, dz, px, pz, hx, hz), a = r[0], b = r[1];
    CV[c] = ax; CV[c + 1] = az; CV[c + 2] = ax + dx * a; CV[c + 3] = az + dz * a; CV[c + 4] = px - hx * b; CV[c + 5] = pz - hz * b; CV[c + 6] = px; CV[c + 7] = pz;
    let s = 0, qx = ax, qz = az, ux = dx, uz = dz, R = 99; for (let k = 1; k <= 10; k++) { bend(i, k / 10, 0); const l = Math.hypot(px - qx, pz - qz), t = Math.acos(Math.min(1, tx * ux + tz * uz)); s += l; if (t > 0.02 && k > 1 && k < 10) R = Math.min(R, l / t); qx = px; qz = pz; ux = tx; uz = tz; } CL[i] = Math.max(s, 0.1); CR[i] = Math.sqrt(2.1 * R);
  }

  /** he turns round where he stands; in the joint between two pieces of a street it may be the next one he is on */
  function round(i) {
    const on = M[i] ? S[i] + U[i] * CL[i] - E[i].L : -1, e = on > 0 ? next[i].e : E[i], d = (on > 0 ? next[i].d : D[i]) ^ 1, s = on > 0 ? on : M[i] ? on + e.L : S[i]; leave(i);
    next[i] = { e, d, x: 0, z: 0, hx: 0, hz: 0, r: 0, seen: -9, red: false, line: 0 }; room(e, PW[i], M[i] ? first(e, d) : hint[i], d); CB[i] = lo + (hi - lo) * REL[i]; CE[i] = Math.max(0.3, Math.min(e.L - 0.3, e.L - s + 0.4));
    curve(i, HX[i], HZ[i]); CR[i] = Math.max(CR[i], 0.9); BL[i] = BH[i] = BW[i] = 0; SIDE[i] = 0; M[i] = 1; U[i] = O[i] = OT[i] = STOOD[i] = 0;
  }

  /* ── the junction: those whose ways cross are not in it together. Who has waited long enough holds the others up; once he may go, those behind him follow for a while ── */
  function let_(n, q) {                                                           // may one go through n by the way q
    const M = n.m * n.m, w = n.wait[q], mine = clock - n.last[q] < 2.5 && clock - n.from[q] < (n.rank[q] < 4 ? 9 : 2); for (let p = 0; p < M; p++) { if (!n.cross[q * M + p]) continue; if (n.cnt[p] > 0) return false; if (mine) continue; const v = clock - n.seen[p] < 0.5 ? n.wait[p] : 0; if (v && (!w || v < w) && clock - v > patience(n.rank[p], n.rank[q])) return false; } return true;
  }
  const patience = (a, b) => (a >> 1 < 2 && b >> 1 < 2 ? 12 : a < b ? 2.5 : a > b ? (b < 2 ? 25 : 13) : 6);
  /** is there room where he comes out; and, out of a side street into a greater one, a gap */
  function gap(i, n, a, m) {
    const side = (E[i].k > m.e.k && m.e.k < 2) || (SIDE[i] !== 0 && n.any); if (!side && !n.any) return true; const w = n.wait[a * n.m + n.arms.indexOf(m)], since = Math.max(w ? clock - w : 0, STOOD[i] - 6), need = side ? Math.max(0.25, 1.5 - since * 0.2) : 0; along(m.e, m.d, CE[i], CB[i], m.d ? m.e.n - 2 : 0); const x = px, z = pz, hx = tx, hz = tz, i0 = cellOf(x - 15 - gx0), i1 = cellOf(x + 15 - gx0), j0 = cellOf(z - 15 - gz0), j1 = cellOf(z + 15 - gz0);
    for (let r = j0; r <= j1; r++) for (let c = i0; c <= i1; c++) for (let j = head[r * CN + c]; j >= 0; j = link[j]) { if (j === i || HX[j] * hx + HZ[j] * hz < 0.5) continue; const dx = X[j] - x, dz = Z[j] - z, s = dx * hx + dz * hz, o = Math.abs(dz * hx - dx * hz) - PW[i] - PW[j]; if (side && o < 0.35 && s < PL[j] + 1.5 && s > -((STOOD[j] > since ? 8 : V[j] * need) + PL[j] + 1)) return false; if (n.any && o < 0.1 && V[j] < 1.2 && s > -PL[j] - 1 && s < PL[j] + 2 * PL[i] + 0.8) return false; } return true;
  }
  function leave(i) { if (UP[i]) { UP[i].cnt[UQ[i]]--; UP[i] = null; } if (IN[i]) { IN[i].cnt[IQ[i]]--; IN[i] = null; } }

  /** how far apart two of them are (their outlines): below nought they touch */
  function apart(x, z, hx, hz, k, j) {
    const dx = X[j] - x, dz = Z[j] - z, P = BODY[k], Q = BODY[sort[j]], c = Math.abs(hx * HX[j] + hz * HZ[j]), s = Math.abs(hx * HZ[j] - hz * HX[j]), a = Math.abs(dx * hx + dz * hz), b = Math.abs(dz * hx - dx * hz), e = Math.abs(dx * HX[j] + dz * HZ[j]), f = Math.abs(dz * HX[j] - dx * HZ[j]); let g = 1e9;
    for (let p = 0; p < 2; p++) for (let q = 0; q < 2; q++) { const L = p ? P[3] : P[0], W = p ? P[1] : P[2], l = q ? Q[3] : Q[0], w = q ? Q[1] : Q[2]; g = Math.min(g, Math.max(a - L - l * c - w * s, b - W - l * s - w * c, e - l - L * c - W * s, f - w - L * s - W * c)); } return g;
  }
  /** as fast as one may go with g metres to one who goes v before him */
  const safe = (g, v) => (g <= 0 ? Math.max(0, v - 1) : Math.max(0, Math.sqrt(1.9 + 7 * g + v * v) - 1.38));

  const shift = new Float32Array(32), cap = new Float32Array(32), near = new Int16Array(64), HELD = new Uint8Array(MAX), BW = f32();      // HELD: the one who walks stands in his way, or in the way of those before him; BW: how far to the left he may then go in a bend
  function drive(i, dt) {
    const e = E[i], d = D[i], k = sort[i], v = V[i], L = PL[i], W = PW[i], m = next[i], ax = BX[i] + HX[i] * WB[i], az = BZ[i] + HZ[i] * WB[i], ahead = 2.2 + v * 0.55; let want = V0[i] * PACE[e.k];
    // a little further on: that way he looks
    if (M[i]) { const u = U[i] + ahead / CL[i]; if (u < 1) bend(i, u, O[i]); else along(m.e, m.d, CE[i] + (u - 1) * CL[i], CB[i] + O[i], m.d ? m.e.n - 2 : 0); } else hint[i] = along(e, d, S[i] + ahead, O[i], hint[i]);
    let gx = px - ax, gz = pz - az; { const l = Math.hypot(gx, gz) || 1; gx /= l; gz /= l; }
    // who has stood half a minute at a junction though no light is red, or anywhere longer than a red light lasts, goes on through those who stand there like him: better that for a moment than a street that stays shut
    if (THRU[i] > 0) THRU[i] -= dt; else if (STOOD[i] > 30 && ((i ^ ticks) & 7) === 0 && (STOOD[i] > 75 || M[i] || e.L - S[i] < 18)) { const q = light && light(X[i], Z[i], Math.atan2(HX[i], -HZ[i]) * 57.29578); if (STOOD[i] > 75 || !q || q.state === 'green') THRU[i] = 5; }
    const thru = THRU[i] > 0; let within_ = false;                                       // (within_: just now he is in the middle of one of them: he does not stop there, not for a red light either)
    // where else he might go: his own place, the one he is making for; when he looks about, a file to either side
    let n = 2; const inBend = M[i] === 1; if (inBend) { lo = BL[i]; hi = BH[i]; } else room(e, W, hint[i], d); shift[0] = 0; shift[1] = OT[i] - O[i]; cap[0] = cap[1] = want; const look = (LOOK[i] -= dt) <= 0; let l0 = lo;
    const held = HELD[i] > 0 && k < 3, dare = Math.max(0.5, 2.2 - 0.3 * STOOD[i]); let why = 0;
    if (look) {
      LOOK[i] = 0.3 + 0.2 * rnd(); const a = O[i];
      // he who walks stands there: any place across the street will do, for all on two wheels the other half too if nobody comes; for a car as well, once it has waited a while
      if (held) { l0 = k > 1 && !(k === CAR && STOOD[i] > 5) ? lo : inBend ? BW[i] : e.one ? lo : yonder(e, W, hint[i], d); for (let o = Math.max(l0, a - 3.6), h = Math.min(hi, a + 3.6); n < 28; o += 0.3) { shift[n] = Math.min(o, h) - a; cap[n++] = want; if (o >= h) break; } }
      else { if (!e.one && k < 2 && e.k < 3 && !inBend && v > 2 && e.L - S[i] > 25) l0 = lo - 1.3; const step = k < 2 ? 0.75 : 1.4; for (let q = 1; q < (k === BUS ? 1 : 3); q++) for (let s = -1; s < 2; s += 2) { const o = a + s * q * step; if (o >= l0 && o <= hi) { shift[n] = s * q * step; cap[n++] = want; } } }
      shift[n] = (inBend ? 0 : aim(i, e, hint[i])) - a; cap[n++] = want;
    }
    // the others
    let nn = 0, right = 9, left = 9; const cx = X[i] + gx * 5, cz = Z[i] + gz * 5, i0 = cellOf(cx - 13 - gx0), i1 = cellOf(cx + 13 - gx0), j0 = cellOf(cz - 13 - gz0), j1 = cellOf(cz + 13 - gz0), pad = k < 2 ? 0.14 : 0.3;
    for (let r = j0; r <= j1; r++) for (let c = i0; c <= i1; c++) for (let j = head[r * CN + c]; j >= 0; j = link[j]) {
      if (j === i) continue; if (thru && V[j] < 0.4 && STOOD[j] > 5) { if (!within_ && apart(X[i], Z[i], HX[i], HZ[i], k, j) < 0.05) within_ = true; continue; } const dx = X[j] - X[i], dz = Z[j] - Z[i], a = dx * gx + dz * gz, b = dz * gx - dx * gz; if (a > 18 || a < -9 || b > 6 || b < -6) continue;
      const cs = HX[j] * gx + HZ[j] * gz, sn = HZ[j] * gx - HX[j] * gz, ca = Math.abs(cs), sa = Math.abs(sn), g = a - L - PL[j] * ca - PW[j] * sa, w = W + PL[j] * sa + PW[j] * ca, va = V[j] * cs, vb = V[j] * sn, ab = Math.abs(b) - w;
      if (g < 1 && g > -2 * L - 2 * PL[j] - 1 && ab < 1 && nn < 64) near[nn++] = j;
      if (g > 0) { const t = Math.min(1.2, g / Math.max(0.8, v - va)); for (let q = 0; q < n; q++) { const o = b - shift[q], c1 = Math.abs(o) - w; if (held && cs < -0.5 && c1 < 0.3 && O[i] + shift[q] < lo - 0.05 && g < (V[j] + 2) * dare) cap[q] = 0; if (c1 < pad) { const u = va < -0.5 ? safe(g * 0.5 - 0.35, 0) : safe(g - 0.35, va); cap[q] = Math.min(cap[q], u); if (q === 0 && HELD[j] && V[j] < 1.2 && u < 3) why = 1; } else if (sa > 0.17 && Math.abs(o + vb * t) - w < pad && a < 14) cap[q] = Math.min(cap[q], safe(g + 0.4, Math.max(va, 0))); } }
      else if (g > -2 * L - 2 * PL[j] * ca - 0.2) { if (b > 0) right = Math.min(right, ab); else left = Math.min(left, ab); if (look) for (let q = 2; q < n; q++) if (shift[q] * b > 0 && Math.abs(shift[q]) > ab - 0.12) cap[q] = -1; }
      else if (look && V[j] > v) { const back = -a - L - PL[j]; if (back < (V[j] - v) * 1.2) for (let q = 2; q < n; q++) if (shift[q] * b > 0 && Math.abs(shift[q]) > ab - 0.1) cap[q] = -1; }
    }
    if (within_ && THRU[i] < 0.5) THRU[i] = 0.5;
    // the one who walks there: a wide berth while he moves; round him who stands, slowly, where a motorbike just fits between him and the kerb
    { const dx = ex - X[i], dz = ez - Z[i], a = dx * gx + dz * gz, b = dz * gx - dx * gz; if (a < 20 && a > -L - 0.6 && Math.abs(b) < 6) {
      const g = a - L - 0.35, t = Math.min(1.5, Math.max(0, g) / Math.max(1, v)), vb = wvz * gx - wvx * gz, least = Math.hypot(wvx, wvz) > 0.25 || k > 2 ? 0.55 : k < 2 ? 0.10 : 0.35;
      for (let q = 0; q < n; q++) { const o0 = Math.abs(b - shift[q]) - W - 0.25, o = Math.min(o0, Math.abs(b + vb * t - shift[q]) - W - 0.25); if (g < 0 ? o0 < 0.08 && (a > 0.3 || (q && a > -L)) : o < least) { cap[q] = Math.min(cap[q], g < 0 ? 0 : safe(g - 0.9, 0)); if (q === 0 && g < 14) why = 1; } else if (o < 1.2 && g < 7) cap[q] = Math.min(cap[q], o < 0.3 ? 1.3 : o < 0.55 ? 2.2 : 3.8); }
    } }
    HELD[i] = why;
    if (look) { let best = -9, pick = 1; for (let q = 0; q < n; q++) { const o = O[i] + shift[q]; let s = cap[q] - (held ? 0.12 : 0.35) * Math.abs(shift[q]) - (q === n - 1 ? 0 : (held ? 0.06 : 0.25) * Math.abs(o - (O[i] + shift[n - 1]))) - (o < lo ? (held ? 0.3 : 0.8) : 0); if (q === 1) s += 0.15; if (s > best) { best = s; pick = q; } } OT[i] = Math.min(hi, Math.max(l0, O[i] + shift[pick])); if (pick > 1) cap[1] = cap[pick]; }
    want = Math.min(want, cap[0], Math.abs(OT[i] - O[i]) > 0.1 ? Math.max(cap[1], 0.4) : 99);

    // bends ahead, the junction
    if (inBend) { want = Math.min(want, CR[i] * (k === BUS ? 0.8 : 1)); if (UP[i] && STOOD[i] > 6) { UP[i].cnt[UQ[i]]--; UP[i] = null; } }                                                            // (who is stuck in the middle of a junction does not keep all others from it: they go round him)
    else {
      if (e.slow) { const T = e.S, t = d ? e.L - S[i] : S[i]; let q = 0; while (q < e.n - 1 && T[q] < t) q++; if (d) q--; for (; q >= 0 && q < e.n && Math.abs(T[q] - t) < 14; q += d ? -1 : 1) if (e.V[q] < 20) want = Math.min(want, Math.sqrt(e.V[q] * e.V[q] + 4.4 * Math.abs(T[q] - t))); }
      if (m) {
        const to = e.L - CS[i] - S[i]; if (to < 25) want = Math.min(want, Math.sqrt(CR[i] * CR[i] + 4.4 * Math.max(0, to)));
        const nd = d ? e.a : e.b; if (light && e.k < 2 && e.L - S[i] < 60 && (UP[i] !== nd || !nd.any)) { const A = nd.arms[armIn(i)];                        /* (the stop line may lie before a mere joint of the street, a few metres from the junction) */ if (clock - A.seen > 0.5 && e.L - S[i] < 42) { A.seen = clock; const q = light(X[i], Z[i], Math.atan2(HX[i], -HZ[i]) * 57.29578); A.red = !!q && q.state !== 'green'; A.line = q ? S[i] + q.d : 0; } const at = A.line - S[i] - L + FA[i]; if (A.red && at > -1) want = Math.min(want, Math.sqrt(5 * Math.max(0, at - 0.3))); }
        if (UP[i] !== nd && to < 9 && to > 3 && (nd.a0[WAY[i]] > 0 || nd.a1[WAY[i]] < 1)) { room(e, W, hint[i], d); const r = hi > lo ? (O[i] - lo) / (hi - lo) : 0.5; if (beside(e, nd, WAY[i], r) > late(k)) choose(i, r); } if (UP[i] === nd && nd.any && STOOD[i] > 1 && e.L - nd.arms[armIn(i)].r - L + FA[i] - S[i] > 0.4) { nd.cnt[UQ[i]]--; UP[i] = null; }
        if (UP[i] !== nd && next[i] === m) { const A = armIn(i), at = e.L - Math.max(nd.arms[A].r + 0.3 + L - FA[i], CS[i] + 0.05) - S[i]; if (at < v * v / 5 + 1.6) { const q = A * nd.m + nd.arms.indexOf(m), shut_ = !within_ && light && nd.any && e.k < 2 && nd.arms[A].red && nd.arms[A].line - S[i] - L + FA[i] > -1, free = !shut_ && (thru || ((!nd.any || cap[0] > 1) && gap(i, nd, A, m))); if (free && (!nd.any || let_(nd, q) || ((thru || (k < 2 && STOOD[i] > 20)) && !nd.arms[A].red))) { if (UP[i]) UP[i].cnt[UQ[i]]--; UP[i] = nd; UQ[i] = q; nd.cnt[q]++; nd.wait[q] = 0; if (clock - nd.last[q] > 2.5) nd.from[q] = clock; nd.last[q] = clock; } else { want = Math.min(want, Math.sqrt(5 * Math.max(0, at))); if (at < 3 && free) { if (!nd.wait[q] || clock - nd.seen[q] > 1) nd.wait[q] = clock; nd.seen[q] = clock; } } } }
      } else want = Math.min(want, Math.sqrt(4 * Math.max(0, e.L - 1.2 - S[i])));
    }

    if (BACK[i] > 0) { BACK[i] -= dt; V[i] = 0; STOOD[i] += dt; if (BACK[i] > 1) back(i, dt, nn); return; }
    const v1 = want < v ? Math.max(want, v - (want < v * 0.5 ? 6.5 : 4) * dt, 0) : Math.min(want, v + ACC[k] * dt), ds = v1 * dt;
    // to the side, as fast as he goes forward lets him, and never into one beside him
    let dO = OT[i] - O[i]; { const w = Math.min(k === BUS ? 0.5 : k === CAR ? 0.8 : 1.2, Math.max(0.26 * v1, k < (held ? 3 : 2) && STOOD[i] > (held ? 0.2 : 1) && cap[1] > 1 ? (!held ? 0.3 : k < 2 ? 0.55 : 0.35) : 0)) * dt; dO = Math.max(-w, Math.min(w, dO)); if (dO > 0 && right < 0.16 || dO < 0 && left < 0.16) dO = 0; }
    let mode = M[i], s1 = S[i], u1 = U[i], o1 = O[i] + dO, over1 = false;
    if (mode) { u1 += ds / CL[i]; if (u1 >= 1) { over1 = true; s1 = CE[i] + (u1 - 1) * CL[i]; o1 += CB[i]; } }
    else { s1 += ds; if (m && s1 >= e.L - CS[i] && ds > 0 && UP[i] === (d ? e.a : e.b)) { build(i); mode = 1; u1 = Math.min(0.999, ds / CL[i]); o1 = 0; } }
    if (over1) { along(m.e, m.d, s1, o1, m.d ? m.e.n - 2 : 0); pose(i); } else stand(i, mode, s1, u1, o1);
    let by = hit(i, nn);
    if (by < 0) {
      const turn = Math.asin(Math.max(-1, Math.min(1, HX[i] * qhz - HZ[i] * qhx))), lean = dt > 0 && k < 2 ? Math.max(-0.42, Math.min(0.42, v1 * turn / dt / 9.8)) : 0; LEAN[i] += (lean - LEAN[i]) * Math.min(1, 5 * dt);
      take(i); if (mode && !M[i]) OT[i] = 0; V[i] = v1; ROLL[i] = (ROLL[i] + ds) % 1000; STOOD[i] = v1 < 0.25 ? STOOD[i] + dt : 0; M[i] = mode; S[i] = s1; U[i] = u1; O[i] = o1;
      if (over1) { if (IN[i]) IN[i].cnt[IQ[i]]--; const nd = d ? e.a : e.b; IN[i] = UP[i] === nd ? nd : null; IQ[i] = UQ[i]; if (UP[i] === nd) UP[i] = null; M[i] = 0; E[i] = m.e; D[i] = m.d; hint[i] = m.d ? m.e.n - 2 : 0; OT[i] = o1; IR[i] = m.r; choose(i); }
      if (IN[i] && S[i] - FA[i] - L > IR[i]) { IN[i].cnt[IQ[i]]--; IN[i] = null; } return;
    }
    // held up by one beside him: he gives way to the side, a hand's breadth at a time; where that is no help one of the two draws back a little and lets the other go
    V[i] = 0; STOOD[i] += dt; LEAN[i] *= Math.max(0, 1 - 4 * dt); const wx = by === i ? ex : X[by], wz = by === i ? ez : Z[by];
    if (STOOD[i] > 0.3 && k < 2) { const w = (wz - Z[i]) * HX[i] - (wx - X[i]) * HZ[i] > 0 ? -0.4 * dt : 0.4 * dt; if (M[i]) { lo = BL[i] - 0.3; hi = BH[i] + 0.3; } else room(e, W, hint[i], d); lo = Math.min(by !== i ? lo - (M[i] || e.one ? 0 : 0.8) : M[i] ? BW[i] : e.one ? lo : yonder(e, W, hint[i], d), O[i]); stand(i, M[i], S[i], U[i], O[i] + w); if (O[i] + w >= lo && O[i] + w <= hi && hit(i, nn) < 0) { take(i); O[i] += w; OT[i] = O[i]; LOOK[i] = Math.max(LOOK[i], 0.8); return; } }
    if (by === i && k < 3 && STOOD[i] > 3 && BACK[i] <= 0) BACK[i] = 2.2;                  // (come up too close to him who stands there to turn out: a step back first)
    if (by !== i && STOOD[i] > 2 && STOOD[by] > 1.5 && BACK[by] <= 0 && (yields(i, by) || STOOD[i] > 8)) BACK[i] = 3;
  }
  const BACK = f32(), yields = (i, j) => (sort[i] !== sort[j] ? sort[i] < sort[j] : (M[i] ? U[i] : -1) < (M[j] ? U[j] : -1) || (M[i] === M[j] && U[i] === U[j] && i > j));
  function back(i, dt, nn) { const w = -0.5 * dt, s = M[i] ? S[i] : Math.max(0, S[i] + w), u = M[i] ? Math.max(0, U[i] + w / CL[i]) : U[i]; stand(i, M[i], s, u, O[i]); if (hit(i, nn) < 0) { take(i); S[i] = s; U[i] = u; } }
  /* where he would stand: the rear wheel follows the front one. Is anybody in the way there (himself: the one who walks) */
  let qx = 0, qz = 0, qhx = 0, qhz = 0, qbx = 0, qbz = 0;
  function pose(i) { qhx = px - BX[i]; qhz = pz - BZ[i]; const l = Math.hypot(qhx, qhz) || 1; qhx /= l; qhz /= l; qbx = px - qhx * WB[i]; qbz = pz - qhz * WB[i]; qx = px - qhx * FA[i]; qz = pz - qhz * FA[i]; }
  function stand(i, mode, s, u, o) { if (mode) bend(i, u, o); else hint[i] = along(E[i], D[i], s, o, hint[i]); pose(i); }
  function take(i) { X[i] = qx; Z[i] = qz; HX[i] = qhx; HZ[i] = qhz; BX[i] = qbx; BZ[i] = qbz; }
  const walker = (x, z, hx, hz, L, W) => { const dx = ex - x, dz = ez - z; return Math.max(Math.abs(dx * hx + dz * hz) - L, Math.abs(dz * hx - dx * hz) - W); };
  function hit(i, nn) {
    const k = sort[i], L = PL[i], W = PW[i]; for (let q = 0; q < nn; q++) { const g = apart(qx, qz, qhx, qhz, k, near[q]); if (g < 0.07 && g < apart(X[i], Z[i], HX[i], HZ[i], k, near[q]) - 1e-5) return near[q]; }
    const g = walker(qx, qz, qhx, qhz, L, W); return g < 0.26 && g < walker(X[i], Z[i], HX[i], HZ[i], L, W) ? i : -1;
  }
  const IR = f32(), BL = f32(), BH = f32(), WAY = new Int16Array(MAX);
  /** the place across he makes for at the point q of a street: the one he likes; near its end, the part from which he goes on */
  function aim(i, e, q) {
    const a = liked(i, e, q, D[i]); if (!next[i] || (e.L - S[i] > 50 && q === hint[i])) return a; const n = D[i] ? e.a : e.b, g = WAY[i], p0 = n.a0[g], p1 = n.a1[g]; if (p0 === 0 && p1 === 1) return a;
    const l0 = lo, h0 = hi; part(e, PW[i], q, D[i], p0, p1); const l = lo, h = hi; lo = l0; hi = h0; if (SIDE[i] > 0 && next[i].e.k === 3) return Math.max(lo, hi - 0.8); return sort[i] > 1 ? (SIDE[i] > 0 ? h : SIDE[i] < 0 ? l : Math.min(h, Math.max(l, a))) : l + (h - l) * REL[i];
  }

  /* ── who comes, who goes ── */
  let crowd = CROWD.chieu, acts = 0, total = 0, ax0 = 1e9, az0 = 1e9, atAct = -9, raw = 0; const act = [], cum = new Float32Array(5000), ring = new Float32Array(24);
  /** the streets round about, how many should be in them, and how far out they are kept: up to 230 m, or as far as the number allows */
  function about() {
    acts = 0; let sum = 0; const R = 235; ring.fill(0);
    for (const T of G.squares.values()) {
      const ox = T.i * TS, oz = T.j * TS; if (ex < ox - R || ex > ox + TS + R || ez < oz - R || ez > oz + TS + R) continue;
      for (const e of T.net.edges) {
        const d0 = Math.hypot(e.mx - ex, e.mz - ez); if (e.gone || e.shut || acts >= cum.length || e.L < 6 || d0 > R + e.L * 0.6) continue; const w = 2 * e.w * crowd[e.k] * (e.few ?? (e.few = C.few(e.mx, e.mz))), m = Math.ceil(e.L / 16), h = m / e.L; sum += w * e.L; act[acts] = e; cum[acts++] = sum;
        let k = 0; for (let q = 0; q < m; q++) { const s = (q + 0.5) / h; while (k < e.n - 2 && e.S[k + 1] < s) k++; const f = (s - e.S[k]) / (e.S[k + 1] - e.S[k]), d = Math.hypot(e.X[k] + (e.X[k + 1] - e.X[k]) * f - ex, e.Z[k] + (e.Z[k + 1] - e.Z[k]) * f - ez) / 10; if (d < 24) ring[d | 0] += w / h; }
      }
    }
    total = 0; far = 0; for (let q = 0; q < 23 && (q < 12 || total + ring[q] < MAX * 0.88); q++) { total += ring[q]; far += 10; } ax0 = ex; az0 = ez; atAct = clock;
  }
  const clear = (x, z, hx, hz, L, k) => { const i0 = cellOf(x - 10 - gx0), i1 = cellOf(x + 10 - gx0), j0 = cellOf(z - 10 - gz0), j1 = cellOf(z + 10 - gz0); for (let r = j0; r <= j1; r++) for (let c = i0; c <= i1; c++) for (let j = head[r * CN + c]; j >= 0; j = link[j]) { const dx = X[j] - x, dz = Z[j] - z, s = Math.abs(hx * HZ[j] - hz * HX[j]), c = Math.abs(hx * HX[j] + hz * HZ[j]); if (Math.abs(dx * hx + dz * hz) < L + 0.9 + PL[j] * c + PW[j] * s && Math.abs(dz * hx - dx * hz) < k + 0.15 + PL[j] * s + PW[j] * c) return false; } return Math.hypot(x - ex, z - ez) > L + 1.5; };
  /** one more, if there is a place for it where the dice fall: beyond `least` metres, or anywhere in a square that has only just come */
  function come(least) {
    if (count >= MAX || !acts) return false; let i = 0; while (on[i]) i++;
    const r = rnd() * cum[acts - 1]; let a = 0, b = acts - 1; while (a < b) { const c = (a + b) >> 1; if (cum[c] < r) a = c + 1; else b = c; } const e = act[a], d = e.one ? 0 : rnd() < 0.5 ? 0 : 1, s = rnd() * e.L; if (e.gone) return false; along(e, d, s, 0, 0); const D0 = Math.hypot(px - ex, pz - ez); if (D0 > far - 3 || (D0 < least && !e.T.raw)) return false;
    // how many there are along here already, against how many there should be
    let have = 0; const mine = px, mz = pz, i0 = cellOf(px - 20 - gx0), i1 = cellOf(px + 20 - gx0), j0 = cellOf(pz - 20 - gz0), j1 = cellOf(pz + 20 - gz0); for (let r_ = j0; r_ <= j1; r_++) for (let c = i0; c <= i1; c++) for (let j = head[r_ * CN + c]; j >= 0; j = link[j]) if (E[j] === e && D[j] === d && Math.abs(S[j] - s) < 20) have += sort[j] === CAR ? 1.6 : sort[j] === BUS ? 3 : 1;
    const wish = (Math.min(e.L, s + 20) - Math.max(0, s - 20)) * (e.one ? 2 : 1) * e.w * crowd[e.k] * (e.few ?? 1) * share; if (have + rnd() > wish) return false;
    let q = rnd(), k = 0; const mix = now.mix[e.k]; while (k < 3 && (q -= mix[k]) > 0) k++; if (e.no[nowhere(k) + d]) return false;
    const B = BODY[k]; sort[i] = k; PL[i] = B[0]; PW[i] = B[1]; FA[i] = B[4]; WB[i] = B[5]; REL[i] = k === BIKE ? 1 - Math.pow(rnd(), 1.25) : rnd(); const o = liked(i, e, along(e, d, s, 0, 0), d); along(e, d, s, o, 0); const x = px - tx * FA[i], z = pz - tz * FA[i]; if (s < B[0] + 1 || s > e.L - 3 || !clear(x, z, tx, tz, B[0], B[1])) return false;
    on[i] = 1; count++; E[i] = e; D[i] = d; M[i] = 0; THRU[i] = 0; S[i] = s; U[i] = 0; O[i] = OT[i] = o; hint[i] = 0; X[i] = x; Z[i] = z; HX[i] = tx; HZ[i] = tz; BX[i] = px - tx * WB[i]; BZ[i] = pz - tz * WB[i]; LEAN[i] = STOOD[i] = BACK[i] = 0; LOOK[i] = rnd() * 0.4; ROLL[i] = rnd() * 9; UP[i] = IN[i] = null;
    V0[i] = k === BIKE ? 6.1 + 3.2 * (rnd() + rnd()) / 2 + (rnd() < 0.08 ? 1.6 : 0) : k === CYCLE ? 2.8 + 1.1 * rnd() : k === CAR ? 6.6 + 2.4 * rnd() : 5.6 + 1.2 * rnd(); V[i] = V0[i] * PACE[e.k] * 0.8; choose(i); if ((!next[i] && !(d ? e.a : e.b).open) || next[i] && e.L - s < Math.max(CS[i], (d ? e.a : e.b).arms[armIn(i)].r + B[0]) + 2) { on[i] = 0; count--; next[i] = null; E[i] = null; return false; }
    const c = cellOf(z - gz0) * CN + cellOf(x - gx0); link[i] = head[c]; head[c] = i; LATE[i] = 0; fresh[i] = 1; return true;
  }
  let turn = 0, old = 0, ticks = 0, share = 1; const LATE = new Uint8Array(MAX), fresh = new Uint8Array(MAX);
  function gone(i) { leave(i); on[i] = 0; count--; E[i] = next[i] = null; }
  return {
    /** how many there are of those there should be: 1, or less on a holiday */
    quiet(k) { if (k === share) return; if (k < share) for (let i = 0; i < MAX; i++) if (on[i] && rnd() > k / share) gone(i); share = k; cells(); },
    /** streets were closed, or opened again: who drives where nobody may now is gone, and the rest fill up as after a jump */
    anew() { for (let i = 0; i < MAX; i++) if (on[i]) { const c = nowhere(sort[i]); if (E[i].shut || E[i].no[c + D[i]] || (next[i] && (next[i].e.shut || next[i].e.no[c + next[i].d]))) gone(i); } cells(); for (const T of G.squares.values()) T.raw = true; raw = 1.2; atAct = -9; },
    on, sort, X, Z, HX, HZ, V, O, S, E, D, M, U, LEAN, ROLL, STOOD, THRU, PL, PW, FA, WB, UP, UQ, IN, IQ, next, get count() { return count; }, get total() { return total; }, get far() { return far; }, get acts() { return acts; },
    fresh, lag: i => (LATE[i] ? old : 0), lost() { for (let i = 0; i < MAX; i++) if (on[i] && (E[i].gone || (next[i] && next[i].e.gone))) gone(i); atAct = -9; },
    apart: (i, j) => apart(X[i], Z[i], HX[i], HZ[i], sort[i], j),
    /** another year: who drives is chosen anew */
    become(h) { now = h; hour = null; atAct = -9; for (let i = 0; i < MAX; i++) if (on[i]) gone(i); },
    /** a square that is new: near him its streets are full at once, further off they fill as he comes */
    fill(T) { const dx = Math.max(T.i * TS - ex, ex - (T.i + 1) * TS, 0), dz = Math.max(T.j * TS - ez, ez - (T.j + 1) * TS, 0); if (dx * dx + dz * dz > 230 * 230) return; T.raw = true; raw = 1.2; atAct = -9; let left = false; for (let i = 0; i < MAX; i++) if (on[i] && (E[i].no[nowhere(sort[i]) + D[i]] || (!next[i] && (D[i] ? E[i].a : E[i].b).arms.length > 1))) { gone(i); left = true; } if (left) cells(); },
    step(dt, x, z, id) {
      if (id !== hour) { hour = id; crowd = CROWD[id].map(v => v * now.crowd); atAct = -9; for (const T of G.squares.values()) T.raw = true; raw = 1.2; for (let i = 0; i < MAX; i++) if (on[i] && total && rnd() > 0.45) gone(i); }
      const jump = Math.hypot(x - ex, z - ez); if (jump > 60) { for (const T of G.squares.values()) T.raw = true; raw = 1.2; wvx = wvz = 0; } else if (dt > 0) { const f = Math.min(1, dt * 6); wvx += ((x - ex) / dt - wvx) * f; wvz += ((z - ez) / dt - wvz) * f; } ex = x; ez = z; clock += dt;
      cells(); turn ^= 1; ticks++; for (let i = 0; i < MAX; i++) if (on[i]) { const dx = X[i] - ex, dz = Z[i] - ez; if (dx * dx + dz * dz < 4900) drive(i, dt + (LATE[i] ? old : 0)), LATE[i] = 0; else if ((i & 1) === turn) drive(i, dt + (LATE[i] ? old : 0)), LATE[i] = 0; else LATE[i] = 1; } old = dt;
      let left = false; for (let i = 0; i < MAX; i++) if (on[i]) { const a = Math.hypot(X[i] - ex, Z[i] - ez); if (a > far || (STOOD[i] > 20 && a > 90)) { gone(i); left = true; } else if (STOOD[i] > 25 && ((i ^ ticks) & 7) === 0) { const q = light && light(X[i], Z[i], Math.atan2(HX[i], -HZ[i]) * 57.29578); if (q && q.state !== 'green') continue; if (a > 40 || !sees(X[i], Z[i])) { gone(i); left = true; } else if (sort[i] < 2 && !E[i].one && (!M[i] || (!SIDE[i] && !next[i].e.one))) round(i); } } if (left) cells();                                   // (who has stood long before no red light goes, where nobody looks; else he turns round. A place given free is not to be in the cells twice)
      if (clock - atAct > 2 || Math.hypot(ex - ax0, ez - az0) > 10) about();
      const tries = raw > 0 ? 60 : 3 + Math.min(5, Math.max(0, total - count) * 0.05); for (let q = 0; q < tries; q++) come(Math.max(90, far - 45)); if (raw > 0 && (raw -= Math.max(dt, 0.016)) <= 0) for (const T of G.squares.values()) T.raw = false;
    },
  };
}

/* ── the motorbikes that stand before the shops, side by side, their backs to the roadway ── */
const PAVE = GROUND + 0.13, dice = (a, b) => { let h = Math.imul(a | 0, 374761393) ^ Math.imul(b | 0, 668265263); h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
/** the cells of the square under one that stands: closed, or again what they were before it stood there. A lane ends at what stands in it (foot.js: strip), so the net the traffic goes by has them closed too */
function under(T, p, i, shut) {
  const hx = Math.cos(p[i + 2]), hz = Math.sin(p[i + 2]), L = p[i + 3] >= 4 ? 9 : 4, W = p[i + 3] >= 4 ? 3 : 1, had = T.had || (T.had = new Map());
  for (let q = -L; q <= L; q++) for (let e = -W; e <= W; e++) { const c = Math.floor((p[i] + hx * q * 0.23 - hz * e * 0.27) * 2), r = Math.floor((p[i + 1] + hz * q * 0.23 + hx * e * 0.27) * 2), n = r * 400 + c; if (c < 0 || r < 0 || c > 399 || r > 399) continue;
    if (shut) { if (!had.has(n)) had.set(n, [T.walk[n], T.road ? T.road[n] : 0]); T.walk[n] = 0; if (T.road) T.road[n] = 0; } else if (had.has(n)) { const [w, d] = had.get(n); T.walk[n] = w; if (T.road) T.road[n] = d; had.delete(n); } }
}
/** a square's rows: [x, z, the way it looks, a throw of the dice (2 and more: on bare ground, not on a walk; 4 and more: a car; 6 and more: a car on a walk), …] in the square's metres; what they stand on is closed to him who walks. A shop's front is a side of the houses that wears a ground floor of the kit */
function rows(C, T) {
  const at = T.far.geometry.getAttribute('at').array, col = T.far.geometry.getAttribute('col').array, nor = T.far.geometry.getAttribute('nor').array, W = T.walk, out = [], cell = (x, z) => (x < 0 || z < 0 || x >= TS || z >= TS ? 0 : W[Math.floor(z * 2) * 400 + Math.floor(x * 2)]);
  const shop = C.kit.mods.map(m => m.k === 'ground' && /^g_(shop|glass|pho|cafe|roller)/.test(m.n)), keep = ((C.rules && C.rules.keep) || []).map(q => [q[0] - T.i * TS, q[1] - T.j * TS, q[2] + 0.9]).filter(q => q[0] > -5 && q[1] > -5 && q[0] < TS + 5 && q[1] < TS + 5);      // (keep: where he is set down when he comes: street.js)
  for (let v = 0; v + 3 < at.length / 4; v += 4) {
    const m = col[4 * v + 3]; if (!shop[m] || at[4 * v + 1] !== 0 || at[4 * v + 5] !== 0) continue; const x0 = at[4 * v] / 50, z0 = at[4 * v + 2] / 50, x1 = at[4 * v + 4] / 50, z1 = at[4 * v + 6] / 50, w = Math.hypot(x1 - x0, z1 - z0), nx = nor[4 * v] / 127, nz = nor[4 * v + 2] / 127, ux = (x1 - x0) / w, uz = (z1 - z0) / w; if (w < 2.5 || Math.hypot(nx, nz) < 0.9) continue;
    const sx = Math.round((T.i * TS + x0) * 4), sz = Math.round((T.j * TS + z0) * 4), r = dice(sx, sz); if (r > 0.8) continue;
    const on = (s, q) => cell(x0 + ux * s + nx * q, z0 + uz * s + nz * q); let road = false; for (let q = 1; q < 9 && !road; q += 0.25) road = on(w / 2, q) === 1; if (!road) continue;
    const side = dice(sx + 7, sz) < 0.5, slant = 0.35 * (dice(sx, sz + 7) - 0.5); let s = side ? 0.45 : w - 0.45;
    for (let k = 0, n = 2 + Math.floor(dice(sz, sx) * 7); k < n && s > 0.4 && s < w - 0.4; k++) {
      // from the front to the kerb, or to what stands there: with room enough they stand straight, with less aslant, with little along the kerb
      let d = 0.75; while (d < 9 && on(s, d) === 2) d += 0.25; const t = d >= 3.4 ? 0 : d >= 2.95 ? 0.95 : 1.45, half = 0.93 * Math.cos(t) + 0.3 * Math.sin(t), u = dice(sx + k * 13, sz - k * 7), o = d - 0.3 - half - 0.14 * u, at = s; s += (side ? 1 : -1) * ((t === 0 ? 0.62 : t < 1 ? 1.1 : 2) + 0.14 * u); if (d < 2.2 || d >= 9 || dice(sx - k, sz + 3 * k) < 0.12) continue;
      const x = x0 + ux * at + nx * o, z = z0 + uz * at + nz * o, a = Math.atan2(-nz, -nx) + (t || slant) + 0.10 * (dice(sz + k, sx - k) - 0.5), hx = Math.cos(a), hz = Math.sin(a); let ok = true;
      for (let q = -4; q <= 4 && ok; q++) for (let e = -1; e < 2; e++) if (cell(x + hx * q * 0.23 - hz * e * 0.27, z + hz * q * 0.23 + hx * e * 0.27) !== 2) { ok = false; break; }
      for (let q = 0.1; q < 1.05 && ok; q += 0.22) if (on(at, o - half - q) !== 2) ok = false;                                           // a metre between it and the house stays free
      if (ok && !keep.some(q => Math.hypot(x - q[0], z - q[1]) < q[2])) out.push(x, z, a, dice(sx + 31 * k, sz + 17 * k));
    }
  }
  for (const [x, z, a, u] of T.cars || []) if (cell(x, z)) out.push(x, z, a, [0, 6, 2, 4][Math.floor(u)] + u % 1);                      // (what was written down with a street: data/city/drawn, cars and bikes. A motorbike and a car on a walk, a motorbike and a car a kerb's height lower: make/setdown.mjs)
  out.push(...C.standing(T));                                                      // (and what a building of its own, or a quarter, has standing on its ground: city.js, give)
  T.had = null; for (let i = 0; i < out.length; i += 4) under(T, out, i, true);
  return new Float32Array(out);
}

/* ── what they wear ── (colours as the square root of the light they give back, one number each) */
const paint = (...h) => h.map(c => { const l = [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16) / 255).map(v => (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)); return l.reduce((a, v, i) => a + Math.round(Math.sqrt(v) * 255) * 256 ** i, 0); });
const WEAR = {
  bike: paint('#17181b', '#1a1b1f', '#8e1218', '#a3151b', '#b9bcc0', '#1c2f5e', '#e9e8e3', '#5b1a24', '#4a1620', '#2b2e33', '#7f858b', '#1d3b32', '#c8ccd0', '#24262a'), scooter: paint('#efede8', '#f2f0ea', '#17181b', '#9b1a22', '#c4b27c', '#7d3b3f', '#a9b6bd', '#2a3a5c', '#d9d6cd', '#e5c9c9', '#55616a', '#1b1c20', '#8a2030', '#cfd4d6'),
  cycle: paint('#2f5f8a', '#7a1f26', '#3c4a44', '#5f6468', '#1c1e22', '#a7b4b0'), car: paint('#17181b', '#c3c6c9', '#d9dadb', '#e9e9e6', '#8a8d90', '#5c1b20', '#b7ab8f', '#2a3550'), taxi: paint('#eeeeea', '#e9eae6', '#f0efe9'),
  shirt: paint('#e8e9e8', '#dfe5ea', '#cdd8e2', '#f0eee6', '#8fa6bd', '#5b7694', '#2f3d55', '#b9423c', '#3d4a3e', '#6b6f72', '#d6c9ac', '#7e8f6c', '#26282d', '#a8b8a6', '#c7793d', '#e3dfd2'), woman: paint('#e9b8c4', '#f2efe8', '#d98a9a', '#a9c4d6', '#e7d9a8', '#b8a2c8', '#c94f55', '#3a4a6a', '#8cb0a0', '#f0d2ca'), sun: paint('#d5a3b2', '#8fa8c4', '#c7b48c', '#b9c9b2', '#c48a9b', '#9a92b8', '#7f97a8', '#d8c6b4'),
  legs: paint('#23262d', '#2d3648', '#3a4660', '#1c1d21', '#54524a', '#6d6656', '#2a2b30', '#40506e', '#383a3c'), hat: paint('#24406a', '#e4e2dc', '#17181b', '#8c1c22', '#d98fa2', '#c9ccce', '#5a6a4a', '#d2a53a', '#6f7f8c', '#b4b0a4', '#3b3f45', '#e7c4ce'), skin: paint('#b98a66', '#c69a76', '#a87a56', '#cfa684'),
};

const RIDE = MAX, STAND = 360, SLOTS = RIDE + STAND, ROWS = 5, LISTED = 8192, MOST = 2550, NEAR = 32, MID = 80, SPOTS = 640, LAMP = [0.60, 0.95, 0, 0.94, 0.95, 0];   // MOST: lots of 32 triangles there may be in a picture
export async function traffic(C, base, { ahead = null } = {}) {
  const [meta, buf] = await Promise.all([take(base + 'traffic.json').then(r => { if (!r.ok) throw new Error('traffic.json ' + r.status); return r.json(); }), take(base + 'traffic.bin').then(async r => { if (!r.ok) throw new Error('traffic.bin ' + r.status); return new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); })]);
  const nh = new DataView(buf).getUint32(4, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, nh))), get = (k, A) => new A(buf.slice(8 + nh + H.at[k][0], 8 + nh + H.at[k][0] + H.at[k][1] * A.BYTES_PER_ELEMENT)), pos = get('pos', Int16Array), att = get('att', Uint8Array), quad = get('quad', Uint16Array), nv = meta.corners, nq = meta.quads, looks = meta.looks;
  // every corner of every quad, in the order of the lots: where it is and what it is; which way it looks and how open it lies; its paint
  const TW = 1024, TH = Math.ceil(nq * 4 / TW), place = new Int16Array(TW * TH * 4), way = new Uint8Array(TW * TH * 4), tone = new Uint8Array(TW * TH * 4);
  for (let q = 0; q < nq; q++) for (let c = 0; c < 4; c++) { const v = quad[c * nq + q], o = 4 * (4 * q + c); for (let k = 0; k < 4; k++) { place[o + k] = pos[k * nv + v]; way[o + k] = att[k * nv + v]; tone[o + k] = att[(4 + k) * nv + v]; } }
  const sheet = (data, w, h, format, type) => { const t = new THREE.DataTexture(data, w, h, format, type); t.minFilter = t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; t.unpackAlignment = 1; t.needsUpdate = true; return t; };
  const who = new Float32Array(SLOTS * ROWS * 4), tPlace = sheet(place, TW, TH, THREE.RGBAIntegerFormat, THREE.ShortType), tWay = sheet(way, TW, TH, THREE.RGBAFormat, THREE.UnsignedByteType), tTone = sheet(tone, TW, TH, THREE.RGBAFormat, THREE.UnsignedByteType), tWho = sheet(who, SLOTS, ROWS, THREE.RGBAFormat, THREE.FloatType); tPlace.internalFormat = 'RGBA16I';
  /** the same shapes bareheaded: a helmet (what of a motorbike's rider is painted as a hat: slots 4 and 7) drawn in to the round of a head, its peak with it; coloured as hair, and no longer giving back the sky as paint does, it is hair */
  let shorn = null, tBare = null; function bareheaded() {
    if (shorn) return shorn; shorn = place.slice(); for (const l of looks) if (l.s === 0) for (const [from, n] of l.at) for (const slot of [4, 7]) {
      const V = []; for (let k = from * 64; k < (from + n) * 64; k++) if ((place[4 * k + 3] & 15) === slot) V.push(4 * k); if (!V.length) continue; let x0 = 1e9, y1 = -1e9; for (const v of V) { x0 = Math.min(x0, place[v]); y1 = Math.max(y1, place[v + 1]); }
      const cx = x0 + 107, cy = y1 - 107; for (const v of V) { const dx = place[v] - cx, dy = place[v + 1] - cy, dz = place[v + 2], f = Math.min(1, 97 / Math.max(1, Math.hypot(dx, dy, dz))); shorn[v] = cx - 4 + dx * f; shorn[v + 1] = cy - 6 + dy * f; shorn[v + 2] = dz * f; shorn[v + 3] = place[v + 3] & ~240; }
    } return shorn;
  }
  const axles = new Float32Array(looks.length * 4); looks.forEach((l, i) => axles.set(l.axle, 4 * i));

  /* the shapes */
  const U = { ...C.U, tPlace: { value: tPlace }, tWay: { value: tWay }, tTone: { value: tTone }, tWho: { value: tWho }, uAxle: { value: Array.from({ length: looks.length }, (_, i) => new THREE.Vector4(...axles.subarray(4 * i, 4 * i + 4))) }, uSun: { value: new THREE.Vector3() }, uBeam: { value: 0 }, uCold: { value: 0 } };
  const solid = new THREE.ShaderMaterial({ name: 'traffic', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in uvec2 iL; uniform highp isampler2D tPlace; uniform sampler2D tWay, tTone; uniform highp sampler2D tWho; uniform vec4 uAxle[${looks.length}]; uniform float uCold; out vec3 vN, vC, vW; out vec4 vL; flat out int vS; out float vO;
    vec3 of(float f) { return vec3(mod(f, 256.0), mod(floor(f / 256.0), 256.0), floor(f / 65536.0)) / 255.0; }
    void main() {
      int k = int(iL.x) * 64 + gl_VertexID, s = int(iL.y); ivec2 at = ivec2(k & ${TW - 1}, k >> 10); ivec4 a = texelFetch(tPlace, at, 0); vec4 b = texelFetch(tWay, at, 0) * 255.0, t = texelFetch(tTone, at, 0), A = texelFetch(tWho, ivec2(s, 0), 0), B = texelFetch(tWho, ivec2(s, 1), 0);
      float dp = floor(B.w / 32.0) / 100.0; B.w = mod(B.w, 32.0); vec3 p = vec3(a.xyz) / 1000.0, n = (b.xyz - 128.0) / 127.0; int slot = a.w & 15, turn = (a.w >> 8) & 3, limb = (a.w >> 10) & 3; if (limb > 0 && uCold > 0.5) slot = limb == 1 ? 2 : limb == 2 ? 5 : 3; vS = (a.w >> 4) & 15; if (s >= ${RIDE} && vS > 4) vS = 1;                          // (the lamps of those that stand are out)
     
      if (turn > 0 && s < ${RIDE}) { vec4 x = uAxle[int(B.w)]; vec2 h = vec2(turn == 1 ? x.x : x.y, x.z), q = p.xy - h; float r = -B.x / x.z, c = cos(r), d = sin(r); p.xy = h + vec2(q.x * c - q.y * d, q.x * d + q.y * c); n.xy = vec2(n.x * c - n.y * d, n.x * d + n.y * c); }
      { float c = cos(B.y), d = sin(B.y); p.yz = vec2(p.y * c - p.z * d, p.y * d + p.z * c); n.yz = vec2(n.y * c - n.z * d, n.y * d + n.z * c); }                    // (he leans)
      p *= B.z; float hill = rise(A.xy + A.zw * 1.2), dale = rise(A.xy - A.zw * 1.2); vec3 w = vec3(A.x + p.x * A.z - p.z * A.w, ${GROUND.toFixed(1)} + mix(dale, hill, 0.5 + p.x / 2.4) + p.y + (s >= ${RIDE} ? B.x : -dp), A.y + p.x * A.w + p.z * A.z); vN = vec3(n.x * A.z - n.z * A.w, n.y, n.x * A.w + n.z * A.z);      // (on a slope it stands as the slope does)
      vec3 c = t.rgb; if (slot > 0) { vec4 D = texelFetch(tWho, ivec2(s, slot < 5 ? 3 : 4), 0); vec3 e = of(D[(slot - 1) & 3]); c *= e; } vC = c * c; vO = b.w / 255.0; vO *= vO; vL = texelFetch(tWho, ivec2(s, 2), 0); vW = w;
      vec4 mvPosition = viewMatrix * vec4(w, 1.0); gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    in vec3 vN, vC, vW; in vec4 vL; flat in int vS; in float vO; uniform vec3 uSun; uniform float uBeam; ${C.LIGHT}
    void main() {
      vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n; float d = max(0.0, dot(n, uSun)), o = 0.25 + 0.75 * vO, w = 0.5 + 0.5 * n.y; vec3 v = normalize(cameraPosition - vW); underLeaves(vW, n);
      vec3 l = lightOf(vec4(vL.x * o, vL.y * d * o, vL.z * d * o, vL.w * (0.35 + 0.65 * w) * o), n), c = vC * l;
      if (vS > 1 && vS < 5) {                                                      // paint, chrome, glass give back what stands before them: the sky, or the houses across
        vec3 r = reflect(-v, n); float f = pow(1.0 - clamp(dot(v, n), 0.0, 1.0), 5.0), k = vS == 3 ? 0.6 : vS == 4 ? 0.09 + 0.75 * f : 0.055 + 0.7 * f; float az = atan(r.z, r.x) * 4.5, i = floor(az), e = az - i, h = 0.09 + 0.26 * mix(fract(sin(i * 12.9898) * 43758.5453), fract(sin((i + 1.0) * 12.9898) * 43758.5453), smoothstep(0.42, 0.58, e)), up_ = smoothstep(h - 0.025, h + 0.025, r.y);       // (roofs and crowns of trees stand before the sky, some higher than others)
        vec3 s = mix(mix((uN + uS) * 0.10, skyOn(normalize(vec3(r.x, 0.0, r.z))) * vec3(0.30, 0.29, 0.26), smoothstep(-0.06, 0.02, r.y)), mix(skyOn(normalize(vec3(r.x, 0.05, r.z))), skyOn(vec3(0.0, 1.0, 0.0)), smoothstep(0.1, 0.7, r.y)) * openTo(vL.x, 1.0), up_) * uWhite; vec3 g = (uSunA * vL.y + uSunB * vL.z) * uWhite * smoothstep(0.985, 0.998, dot(r, uSun)) * 9.0;
        c = c * (vS == 3 ? 0.5 : 1.0 - k) + (s * k + g * (vS == 3 ? 0.6 : 0.10)) * o * (vS == 3 ? vC * 1.3 : vec3(1.0));
      } else if (vS == 5) c += vec3(1.0, 0.93, 0.78) * uBeam * max(0.12, dot(n, v)) * 6.0; else if (vS == 6) c += vec3(1.0, 0.03, 0.015) * uBeam * max(0.3, dot(n, v)) * 0.55; else if (vS == 7) c += vC * uBeam * 0.7;
      gl_FragColor = vec4(c, 1.0); ${C.END}
    }` });
  const list = new Uint16Array(LISTED * 2), G = new THREE.InstancedBufferGeometry(), index = new Uint16Array(96); for (let q = 0; q < 16; q++) index.set([4 * q, 4 * q + 1, 4 * q + 2, 4 * q, 4 * q + 2, 4 * q + 3], 6 * q); const iL = new THREE.InstancedBufferAttribute(list, 2); iL.gpuType = THREE.IntType; iL.setUsage(THREE.DynamicDrawUsage); G.setAttribute('iL', iL); G.setIndex(new THREE.BufferAttribute(index, 1)); G.instanceCount = 0; G.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e6);
  const body = new THREE.Mesh(G, solid); body.name = 'traffic'; body.frustumCulled = false; body.matrixAutoUpdate = false;

  /* on the ground and in the air: the shade under each and its shadow from the sun; by night the pool of light before it, its lamps seen from afar. One blending for all: what lies there times the rest, and light on top */
  const soft = new THREE.ShaderMaterial({ name: 'traffic lights', glslVersion: THREE.GLSL3, fog: true, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendEquation: THREE.AddEquation, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec2 corner; in vec4 iA, iB; uniform vec3 uSun; out vec2 vP; out vec4 vD; flat out int vK;
    void main() {
      vK = int(iB.x); vD = iB; vec2 f = iA.zw, r = vec2(-f.y, f.x); vec3 w;                                                      // iB: what it is, half its length, half its width, how strong
      if (vK == 0) { vec2 h = vec2(iB.y + 0.35, iB.z + 0.35); vP = corner * h; w = vec3(iA.x + f.x * vP.x + r.x * vP.y, ${(GROUND + 0.022).toFixed(3)}, iA.y + f.y * vP.x + r.y * vP.y); w.y += rise(w.xz); if (iB.w < 0.0) w.y += 0.13; }
      else if (vK == 1) { vP = corner; float x = iB.y + 3.6 + corner.x * 3.4, y = corner.y * (iB.z > 0.6 ? 2.6 : 1.5); w = vec3(iA.x + f.x * x + r.x * y, ${(GROUND + 0.03).toFixed(3)}, iA.y + f.y * x + r.y * y); w.y += rise(w.xz); }
      else { vP = corner; float back = vK == 3 ? -1.0 : 1.0; vec3 c = vec3(iA.x + f.x * iB.y * back, ${GROUND.toFixed(1)} + rise(iA.xy) + iB.z, iA.y + f.y * iB.y * back), e = cameraPosition - c; float D = length(e), face = dot(normalize(e.xz), f) * back; vec3 a = normalize(cross(vec3(0.0, 1.0, 0.0), e)), b = normalize(cross(e, a)); float s = (vK == 3 ? 0.10 : 0.17) + D * (vK == 3 ? 0.0028 : 0.0042); vD.w *= smoothstep(-0.05, 0.6, face); w = c + (a * corner.x + b * corner.y) * s + e / D * 0.12; }
      vec4 mvPosition = viewMatrix * vec4(w, 1.0); gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    in vec2 vP; in vec4 vD; flat in int vK; uniform float uBeam; uniform vec3 uLamp, uWhite;
    void main() {
      vec4 o; if (vK == 0) { vec2 q = max(abs(vP) - vec2(vD.y - 0.18, max(0.0, vD.z - 0.22)), 0.0); o = vec4(0.0, 0.0, 0.0, abs(vD.w) * (1.0 - smoothstep(0.0, 0.52, length(q)))); }
      else if (vK == 1) { float x = vP.x * 0.5 + 0.5, w = 0.30 + 0.70 * x, y = vP.y / w; float k = smoothstep(0.0, 0.25, x) * (1.0 - smoothstep(0.35, 1.0, x)) * exp(-y * y * 3.2); o = vec4(vec3(1.0, 0.92, 0.74) * k * vD.w, 0.0); }
      else { float r = length(vP); float k = exp(-r * r * 9.0) + 0.22 * (1.0 - smoothstep(0.0, 1.0, r)); o = vec4((vK == 3 ? vec3(1.0, 0.10, 0.05) : vec3(1.0, 0.95, 0.82)) * k * vD.w, 0.0); }
      if (o.a + o.r < 0.004) discard; gl_FragColor = o;
    }` });
  const quads = { a: new Float32Array(SPOTS * 4), b: new Float32Array(SPOTS * 4), n: 0 }, g2 = new THREE.InstancedBufferGeometry(); g2.setAttribute('corner', new THREE.BufferAttribute(new Float32Array([-1, -1, 1, -1, 1, 1, -1, 1]), 2)); g2.setIndex([0, 1, 2, 0, 2, 3]); const qa = new THREE.InstancedBufferAttribute(quads.a, 4), qb = new THREE.InstancedBufferAttribute(quads.b, 4); qa.setUsage(THREE.DynamicDrawUsage); qb.setUsage(THREE.DynamicDrawUsage); g2.setAttribute('iA', qa); g2.setAttribute('iB', qb); g2.instanceCount = 0; g2.boundingSphere = G.boundingSphere; soft.side = THREE.DoubleSide;
  const lights = new THREE.Mesh(g2, soft); lights.name = 'traffic lights'; lights.frustumCulled = false; lights.matrixAutoUpdate = false; lights.renderOrder = 2;
  const group = new THREE.Group(); group.name = 'traffic'; group.matrixAutoUpdate = false; group.add(body, lights); C.group.add(group);

  /* ── who they are ── */
  const ways = net(() => !!C.dip), D = driving(C, ways, (x, z, h) => (C.dip && C.dip(x, z) > 1.5 ? null : barred(x, z, h) || (ahead ? ahead(x, z, h) : null)), (x, z) => { const dx = x - eye.x, dz = z - eye.z, d = Math.hypot(dx, dz), l = Math.hypot(front.x, front.z); return l < 0.01 || d < 3 || (dx * front.x + dz * front.z) / l > cone * d - 3; }), look = new Uint8Array(SLOTS), low = new Float32Array(SLOTS), lod = new Uint8Array(SLOTS).fill(9), bySort = [0, 1, 2, 3, 4].map(s => looks.map((l, i) => i).filter(i => looks[i].s === s)), HOUR = { sang: 0, chieu: 1, toi: 2 };
  const of = (a, r) => a[Math.min(a.length - 1, Math.floor(r * a.length))], WOMEN = new Set(['sun', 'girl', 'shop', 'hat']);
  let now = habits(''); const SCOOTER = /^(sun|office|girl|pair|shop|p_scooter|p_big)$/, HAIR = paint('#15110f', '#1c1613', '#241b16', '#100e0d'), often = (k, h) => looks[k].w[h] * (SCOOTER.test(looks[k].n) ? now.scooters : 1);
  function dress(i, sort, r, s, own = false) {                                              // (own: a car somebody has left there: no taxi)
    const h = HOUR[C.hour] ?? 1; let t = 0; for (const k of bySort[sort]) t += often(k, h); let q = r() * t, k = bySort[sort][0]; for (const c of bySort[sort]) { q -= often(c, h); if (q <= 0) { k = c; break; } } if (own && /^taxi/.test(looks[k].n)) k = bySort[sort].filter(c => !/^taxi/.test(looks[c].n))[Math.floor(r() * 2.99)] ?? k; look[i] = k; const n = looks[k].n, o = 4 * (3 * SLOTS + i), p = 4 * (4 * SLOTS + i);
    who[o] = of(sort === 1 ? WEAR.cycle : n === 'taxi' ? WEAR.taxi : sort === 2 ? WEAR.car : /sun|office|girl|pair|shop|p_scooter|p_big/.test(n) ? WEAR.scooter : WEAR.bike, r()); who[o + 1] = of(n === 'sun' ? WEAR.sun : WOMEN.has(n) ? WEAR.woman : WEAR.shirt, r()); who[o + 2] = of(WEAR.legs, r()); who[o + 3] = of(WEAR.hat, r()); who[p] = of(r() < 0.6 ? WEAR.woman : WEAR.shirt, r()); who[p + 1] = of(WEAR.legs, r()); who[p + 2] = of(WEAR.hat, r()); who[p + 3] = of(WEAR.skin, r());
    if (now.bare && sort === 0) { who[o + 3] = of(HAIR, r()); who[p + 2] = of(HAIR, r()); }                        // (no helmet yet: what covers the head is hair)
    const b = 4 * (SLOTS + i); who[b + 2] = sort > 1 && sort < 4 ? 1 : 0.97 + 0.06 * r(); who[b + 3] = k;
  }
  /** the light where he is, out of the square's own numbers (a corner every four metres) */
  function lit(i, x, z) { const T = C.tiles.get(Math.floor(x / TS) + '_' + Math.floor(z / TS)), o = 4 * (2 * SLOTS + i); if (!T || !T.built) return; const u = (x - T.i * TS) / 4, v = (z - T.j * TS) / 4, c = Math.min(49, Math.floor(u)), r = Math.min(49, Math.floor(v)), a = u - c, b = v - r, L = T.light, p = 4 * (r * 51 + c); for (let m = 0; m < 4; m++) { let l = ((L[p + m] * (1 - a) + L[p + 4 + m] * a) * (1 - b) + (L[p + 204 + m] * (1 - a) + L[p + 208 + m] * a) * b) / 255; if (m === 1) l = Math.min(1, l / sunA); else if (m === 2) l = Math.min(1, l / sunB); who[o + m] = l; } }
  const sunA = Math.max(0.05, C.suns[0][1]), sunB = Math.max(0.05, C.suns[1][1]);

  /** a gate pushed across a railway before a train (C.bars): it holds like a red light, five metres before the track */
  function barred(x, z, h) { if (!C.bars) return null; const hx = Math.sin(h / 57.29578), hz = -Math.cos(h / 57.29578); for (const b of C.bars) { if (!b.shut) continue; const ux = x - b.x, uz = z - b.z; if (Math.abs(ux) > 60 || Math.abs(uz) > 60) continue; const o = -ux * b.dz + uz * b.dx, v = -hx * b.dz + hz * b.dx; if (Math.abs(v) < 0.35 || o * v > 0) continue; const d = Math.abs(o / v), a = (ux + hx * d) * b.dx + (uz + hz * d) * b.dz; if (Math.abs(a) < b.r && d > 3.4 && d < 45) return { state: 'red', d: d - 5 }; } return null; }
  let ring = null, fine = 1, cone = -1, lx = 0, lz = 0, freed = null, hour = null, stood = 0, was = [1e9, 0], dirty = true, tick_ = 0, tris = 0; const eye = new THREE.Vector3(), front = new THREE.Vector3(), S = { x: new Float32Array(STAND), z: new Float32Array(STAND), a: new Float32Array(STAND), car: new Uint8Array(STAND) };
  const put = (kind, x, z, hx, hz, l, w, k) => { if (quads.n >= SPOTS) return; const o = 4 * quads.n++; quads.a[o] = x; quads.a[o + 1] = z; quads.a[o + 2] = hx; quads.a[o + 3] = hz; quads.b[o] = kind; quads.b[o + 1] = l; quads.b[o + 2] = w; quads.b[o + 3] = k; };
  /** the standing ones nearest him: some three hundred */
  function choose(x, z) {
    stood = 0; const R = 95; for (const T of C.tiles.values()) { const p = T.parked; if (!p || x < T.i * TS - R || x > (T.i + 1) * TS + R || z < T.j * TS - R || z > (T.j + 1) * TS + R) continue; for (let k = 0; k < p.length && stood < STAND; k += 4) { const X = p[k] + T.i * TS, Z = p[k + 1] + T.j * TS; if ((X - x) ** 2 + (Z - z) ** 2 > R * R) continue; const i = RIDE + stood; S.x[stood] = X; S.z[stood] = Z; S.a[stood++] = p[k + 2]; let u = Math.floor(p[k + 3] * 1e6); const v = p[k + 3], car = v >= 4; dress(i, car ? 2 : 4, () => dice(u++, u * 3), i, car); who[4 * i] = X; who[4 * i + 1] = Z; who[4 * i + 2] = Math.cos(p[k + 2]); who[4 * i + 3] = Math.sin(p[k + 2]); who[4 * (SLOTS + i)] = v >= 2 && v < 6 ? 0.01 : 0.13; who[4 * (SLOTS + i) + 1] = car ? 0 : v % 1 < 0.5 ? -0.12 : -0.07; S.car[stood - 1] = car ? 1 : 0; lit(i, X, Z); } }
  }
  /** nobody leaves his motorbike in a street closed to them */
  function left(T, p) { const rest = []; for (let i = 0; i < p.length; i += 4) { if (ways.closed(p[i] + T.i * TS, p[i + 1] + T.j * TS)) under(T, p, i, false); else rest.push(p[i], p[i + 1], p[i + 2], p[i + 3]); } return rest.length === p.length ? p : new Float32Array(rest); }
  /** where he is set down (a place he was sent to) nothing stands before his feet */
  function room(T, x, z) {
    const u = x - T.i * TS, v = z - T.j * TS, p = T.parked, rest = [];
    for (let i = 0; i < p.length; i += 4) { const dx = u - p[i], dz = v - p[i + 1], hx = Math.cos(p[i + 2]), hz = Math.sin(p[i + 2]); if (Math.abs(dx * hx + dz * hz) < (p[i + 3] >= 4 ? 3.2 : 2) && Math.abs(dz * hx - dx * hz) < 1.6) under(T, p, i, false); else rest.push(p[i], p[i + 1], p[i + 2], p[i + 3]); }
    T.parked = new Float32Array(rest); for (let i = 0; i < rest.length; i += 4) under(T, rest, i, true);
  }
  body.onBeforeRender = (r, s, cam) => { cam.getWorldPosition(eye); cam.getWorldDirection(front); const e = cam.projectionMatrix.elements, fl = Math.hypot(front.x, front.z), k = fl - Math.abs(front.y) / e[5]; cone = k > 0.15 ? Math.cos(Math.min(3, Math.atan(1 / e[0] / k) + 0.12)) : -1; };
  /** who is drawn, how fine: those before the eye */
  function show(x, z) {
    let n = 0; quads.n = 0; const night = C.U.uGlow.value > 0, fl = Math.hypot(front.x, front.z) || 1, fx = front.x / fl, fz = front.z / fl, seen = Math.hypot(eye.x - x, eye.z - z) < 3;
    /** how far off it is; -1: not in the picture (what is near is always drawn: it may stand half in it) */
    const one = (i, X, Z, sort) => {
      const dx = X - x, dz = Z - z, d = Math.sqrt(dx * dx + dz * dz); if (seen && d > 9 && dx * fx + dz * fz < cone * d - 6) return -1;
      const k = (sort > 1 && sort < 4 ? 1.5 : 1) * fine, q = d < (sort === 4 ? 13 : NEAR) * k ? 0 : d < (sort === 4 ? 36 : MID) * k ? 1 : 2, a = looks[look[i]].at[q]; for (let l = 0; l < a[1] && n < LISTED; l++) { list[2 * n] = a[0] + l; list[2 * n + 1] = i; n++; } return d;
    };
    for (let i = 0; i < RIDE; i++) if (D.on[i]) {
      const X = D.X[i], Z = D.Z[i], hx = D.HX[i], hz = D.HZ[i], [L, W] = BODY[D.sort[i]], d = one(i, X, Z, D.sort[i]), bike = D.sort[i] < 2; if (d < 0 || low[i] > 0.12) continue;
      if (d < 60) put(0, X, Z, hx, hz, L, bike ? 0.30 : W, (night ? 0.62 : 0.55) * Math.min(1, (60 - d) / 15)); if (!night || D.sort[i] === 1) continue;
      if (d < 60) put(1, X, Z, hx, hz, L, W, 0.30 * Math.min(1, (60 - d) / 20)); const facing = ((x - X) * hx + (z - Z) * hz) / Math.max(d, 1), k = Math.min(1, (D.far - d) / 12);
      // the glow of its lamps: one on a motorbike, on a car one at each side, where its shape has them
      const p = looks[look[i]].lamp || LAMP; for (let q = bike ? 0 : -1; q < 2; q += 2) { if (facing > -0.1) put(2, X - hz * q * p[2], Z + hx * q * p[2], hx, hz, p[0], p[1], k); if (facing < 0.1) put(3, X - hz * q * p[5], Z + hx * q * p[5], hx, hz, p[3], p[4], 0.8 * k); }
    }
    for (let k = 0; k < stood; k++) { const i = RIDE + k, d = one(i, S.x[k], S.z[k], S.car[k] ? 2 : 4); if (S.car[k]) { if (d >= 0 && d < 60) put(0, S.x[k], S.z[k], who[4 * i + 2], who[4 * i + 3], BODY[2][0], BODY[2][1], 0.6 * Math.min(1, (60 - d) / 15)); continue; } if (d >= 0 && d < 30) put(0, S.x[k], S.z[k], who[4 * i + 2], who[4 * i + 3], 0.93, 0.28, -0.5 * Math.min(1, (30 - d) / 10)); }
    if (seen) fine = n > MOST ? Math.max(0.2, fine * 0.93) : n < MOST * 0.8 ? Math.min(1, fine * 1.02) : fine;
    G.instanceCount = n; iL.clearUpdateRanges(); iL.addUpdateRange(0, 2 * n); iL.needsUpdate = true; g2.instanceCount = quads.n; for (const a of [qa, qb]) { a.clearUpdateRanges(); a.addUpdateRange(0, 4 * quads.n); a.needsUpdate = true; } tris = n * 32 + quads.n * 2;
  }
  return {
    add(T) { T.parked = left(T, rows(C, T)); ways.add(T); D.lost(); D.fill(T); dirty = true; },                                                 // (a square that comes may make one junction of two: what drove between them is let go)
    drop(T) { ways.drop(T); D.lost(); T.parked = null; dirty = true; },
    /** the moment's day ('2013-06-09'): what goes by, and what heads wear, is that year's */
    setWhen(day) { const h = habits(day); if (JSON.stringify(h) === JSON.stringify(now)) return; if (h.bare !== now.bare) { if (h.bare && !tBare) { tBare = sheet(bareheaded(), TW, TH, THREE.RGBAIntegerFormat, THREE.ShortType); tBare.internalFormat = 'RGBA16I'; } U.tPlace.value = h.bare ? tBare : tPlace; } now = h; D.become(h); dirty = true; },
    tick(dt, x, z) {
      const h = C.hour || 'chieu'; if (h !== hour) { hour = h; dirty = true; const s = h === 'chieu' ? C.suns[1] : C.suns[0]; U.uSun.value.fromArray(s).normalize(); U.uBeam.value = C.U.uGlow.value; }
      for (let t = Math.min(dt, 0.25); t > 1e-6; t -= 0.05) D.step(Math.min(t, 0.05), x, z, h); tick_++;
      const T = C.tiles.get(Math.floor(x / TS) + '_' + Math.floor(z / TS)), gone = Math.hypot(was[0] - x, was[1] - z); if (gone > 12) { lx = x; lz = z; freed = null; } if (T && T.parked && freed !== T && Math.hypot(x - lx, z - lz) < 3) { freed = T; room(T, x, z); dirty = true; }
      if (dirty || gone > 6) { was[0] = x; was[1] = z; dirty = false; choose(x, z); }
      for (let i = 0; i < RIDE; i++) if (D.on[i]) { if (D.fresh[i]) { D.fresh[i] = 0; dress(i, D.sort[i], Math.random, i); lit(i, D.X[i], D.Z[i]); } else if ((i + tick_) % 6 === 0) lit(i, D.X[i], D.Z[i]); const o = 4 * i, l = D.lag(i) * D.V[i]; who[o] = D.X[i] + D.HX[i] * l; who[o + 1] = D.Z[i] + D.HZ[i] * l; who[o + 2] = D.HX[i]; who[o + 3] = D.HZ[i]; const b = 4 * (SLOTS + i); who[b] = D.ROLL[i]; who[b + 1] = D.LEAN[i]; const dp = C.dip ? C.dip(D.X[i], D.Z[i]) : 0; low[i] = dp; who[b + 3] = look[i] + 32 * Math.round(dp * 100); }
      show(x, z); tWho.needsUpdate = true;
    },
    /** a ring of ground [x, z, …] given to those on foot (null: none): nobody drives into it, no motorbike stands there */
    close(r) { if (r === ring) return; ring = r; ways.close(r); D.anew(); for (const T of C.tiles.values()) if (T.parked) { for (let i = 0; i < T.parked.length; i += 4) under(T, T.parked, i, false); T.parked = left(T, rows(C, T)); } freed = null; dirty = true; },
    /** in long sleeves (sleeves.py) */
    cold(on) { U.uCold.value = on ? 1 : 0; },
    /** the share of its traffic a street has: 1, less on a holiday */
    quiet(k) { D.quiet(k); },
    get driving() { return D; }, get stats() { let p = 0; for (const T of C.tiles.values()) if (T.parked) p += T.parked.length / 4; return { on: D.count, far: D.far, stood, parked: p, lots: G.instanceCount, lights: quads.n, tris }; },
  };
}
