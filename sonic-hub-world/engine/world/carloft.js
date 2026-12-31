/* The bodies of the world's cars (cars.js: carBody), drawn as a skin over stations along the car: how wide it is there, how
   high its underside (an arch over each wheel), its shoulder (hood, sill of the windows, lid) and its roof; the windows, the
   lamps, the grille are laid on that skin. No make is copied, no badge, blank plates: a saloon, a hatchback, a
   sport-utility, a pick-up as Californian streets had them about 2010 to 2020 (GUESSED: shapes of their kind, no car's
   drawings). x runs along the car towards its nose, y up, z to its right; metres.
   `own` tells the material what a point is: 1 paint (tinted by the car's colour), -1 glass and lamps (they mirror the sky),
   0 what stays as it is (tyres, trim). */
const lerp = (a, b, t) => a + (b - a) * t, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), smooth = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
/** a smooth line through points [x, y], x rising (monotone cubic: it never swings past them) */
export function line(P) {
  const n = P.length, d = [], m = []; for (let i = 0; i < n - 1; i++) d.push((P[i + 1][1] - P[i][1]) / (P[i + 1][0] - P[i][0]));
  m.push(d[0]); for (let i = 1; i < n - 1; i++) m.push(d[i - 1] * d[i] <= 0 ? 0 : (d[i - 1] + d[i]) / 2); m.push(d[n - 2]);
  for (let i = 0; i < n - 1; i++) { if (!d[i]) { m[i] = m[i + 1] = 0; continue; } const a = m[i] / d[i], b = m[i + 1] / d[i], h = a * a + b * b; if (h > 9) { const t = 3 / Math.sqrt(h); m[i] = t * a * d[i]; m[i + 1] = t * b * d[i]; } }
  return x => { if (x <= P[0][0]) return P[0][1]; if (x >= P[n - 1][0]) return P[n - 1][1]; let i = 0; while (x > P[i + 1][0]) i++; const h = P[i + 1][0] - P[i][0], t = (x - P[i][0]) / h, t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * P[i][1] + (t3 - 2 * t2 + t) * h * m[i] + (-2 * t3 + 3 * t2) * P[i + 1][1] + (t3 - t2) * h * m[i + 1]; };
}

/* top: the shoulder's line from tail to nose; roof: the glasshouse's; doors: where the pillars between the windows stand (x at the sill, x at the head);
   back: how the rear side window ends; cabin: half its width at the roof; low: the sill's height; head, rear, the lamps: [height (the front ones': under the hood's edge), how high, how far they reach round the corner] */
const SPEC = [
  { L: 4.75, W: 1.80, r: 0.325, axle: [1.42, -1.37], low: 0.20, nose: 0.52, tail: 0.40,                                                             // 0 a saloon
    top: [[-2.375, 0.94], [-2.2, 1.01], [-1.72, 1.04], [-0.6, 0.985], [0.98, 0.935], [1.6, 0.875], [2.1, 0.775], [2.375, 0.655]],
    roof: [[-1.76, 1.03], [-1.36, 1.24], [-0.96, 1.385], [-0.35, 1.45], [0.30, 1.385], [0.68, 1.18], [1.02, 0.93]], doors: [-0.37, -1.08], back: [-1.52, -1.06], cabin: 0.60, head: [0, 0.105, 0.33], rear: [0.865, 0.13, 0.30], grille: [0.36, 0.60, 0.34, 0.42] },
  { L: 4.15, W: 1.76, r: 0.315, axle: [1.25, -1.24], low: 0.20, nose: 0.50, tail: 0.30,                                                             // 1 a hatchback
    top: [[-2.075, 0.97], [-1.95, 1.06], [-1.4, 1.05], [-0.4, 0.985], [0.98, 0.94], [1.45, 0.88], [1.85, 0.775], [2.075, 0.65]],
    roof: [[-2.02, 1.05], [-1.86, 1.28], [-1.62, 1.41], [-0.9, 1.475], [-0.2, 1.47], [0.32, 1.38], [0.70, 1.17], [1.02, 0.935]], doors: [-0.36, -1.08], back: [-1.66, -1.38], cabin: 0.59, head: [0, 0.115, 0.33], rear: [0.92, 0.17, 0.26], grille: [0.34, 0.58, 0.32, 0.40] },
  { L: 4.70, W: 1.88, r: 0.355, axle: [1.36, -1.33], low: 0.27, nose: 0.42, tail: 0.28,                                                             // 2 a sport-utility
    top: [[-2.35, 1.06], [-2.22, 1.17], [-1.6, 1.17], [-0.4, 1.10], [1.0, 1.055], [1.6, 1.00], [2.1, 0.90], [2.35, 0.76]],
    roof: [[-2.29, 1.16], [-2.13, 1.46], [-1.92, 1.63], [-1.2, 1.72], [-0.3, 1.73], [0.30, 1.655], [0.70, 1.40], [1.05, 1.05]], doors: [-0.36, -1.18], back: [-2.0, -1.86], cabin: 0.64, head: [0, 0.125, 0.31], rear: [1.03, 0.22, 0.26], grille: [0.42, 0.72, 0.36, 0.46], rails: true },
  { L: 5.35, W: 1.90, r: 0.385, axle: [1.72, -1.62], low: 0.36, nose: 0.34, tail: 0.10,                                                             // 3 a pick-up: its cab, then an open bed
    top: [[-2.675, 1.13], [-2.6, 1.15], [-0.62, 1.15], [0.4, 1.15], [1.24, 1.13], [1.9, 1.09], [2.45, 1.0], [2.675, 0.86]],
    roof: [[-0.60, 1.15], [-0.54, 1.56], [-0.38, 1.76], [0.10, 1.84], [0.52, 1.79], [0.90, 1.51], [1.28, 1.12]], doors: [0.02, null], back: [-0.42, -0.36], cabin: 0.65, head: [0, 0.15, 0.24], rear: [0.93, 0.26, 0.10], grille: [0.52, 0.86, 0.40, 0.50], bed: [-2.56, -0.72] },
];
/** where a kind's lamps are, in its own metres: { hx, hy, hz, tx, ty, tz } — z towards the nose is −, as the drawn car lies */
const lampAt = S => line(S.top)(S.L / 2 - 0.18) - S.head[1] / 2 - 0.04;                  // (its headlamps lie under the hood's edge)
export function loftLamps(k) { const S = SPEC[k]; return { hx: S.W / 2 * 0.70, hy: lampAt(S), hz: -(S.L / 2 - 0.10), tx: S.W / 2 * 0.76, ty: S.rear[0], tz: S.L / 2 - 0.03 }; }
export const loftSize = k => { const S = SPEC[k]; return [S.L, S.W, Math.max(...S.roof.map(p => p[1])) + 0.018]; };

const HEX = h => [1, 3, 5].map(i => { const c = parseInt(h.slice(i, i + 2), 16) / 255; return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; });
const C = { paint: [1, 1, 1], glass: [0.016, 0.021, 0.025], trim: HEX('#1c1d1f'), tyre: HEX('#17171a'), rim: HEX('#a9acae'), hub: HEX('#3b3d40'), lens: HEX('#8d959b'), bowl: HEX('#e4e7ea'), red: HEX('#8a1210'), plate: HEX('#e6e6df'), well: HEX('#0b0b0c'), bed: HEX('#26272a') };

/** kind 0…3, fine: near (true) or some way off → { position, normal, color, own, index } : plain arrays, the car as it is measured above */
export function loft(k, fine) {
  const S = SPEC[k], hw = S.W / 2, X1 = S.L / 2, X0 = -X1, arch = S.r + 0.065, top = line(S.top), roof = line(S.roof), gx0 = S.roof[0][0], gx1 = S.roof[S.roof.length - 1][0], P = [], N = [], K = [], O = [], I = [];
  /* a net of points (rows × columns) as one smooth skin */
  const net = (rows, col, own, flip = false, keep = null) => {
    const m = rows.length, n = rows[0].length, at = P.length / 3, G = new Float64Array(m * n * 3);
    for (const r of rows) for (const p of r) P.push(p[0], p[1], p[2]);
    const tri = (a, b, c) => { if (flip) [b, c] = [c, b]; const A = rows[(a / n) | 0][a % n], B = rows[(b / n) | 0][b % n], D = rows[(c / n) | 0][c % n], ux = B[0] - A[0], uy = B[1] - A[1], uz = B[2] - A[2], vx = D[0] - A[0], vy = D[1] - A[1], vz = D[2] - A[2], x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx; if (x * x + y * y + z * z < 1e-14) return; I.push(at + a, at + b, at + c); for (const q of [a, b, c]) { G[3 * q] += x; G[3 * q + 1] += y; G[3 * q + 2] += z; } };
    for (let i = 0; i < m - 1; i++) for (let j = 0; j < n - 1; j++) { if (keep && !keep(i, j)) continue; const a = i * n + j, b = a + 1, c = a + n, d = c + 1; tri(a, b, d); tri(a, d, c); }
    for (let q = 0; q < m * n; q++) { const l = Math.hypot(G[3 * q], G[3 * q + 1], G[3 * q + 2]) || 1; N.push(G[3 * q] / l, G[3 * q + 1] / l, G[3 * q + 2] / l); K.push(...col); O.push(own); }
  };
  const flat = (q, col, own) => net([[q[0], q[1]], [q[3], q[2]]], col, own);                      // (four corners, seen anticlockwise from outside)
  /* the body */
  const wide = x => { const t = clamp((x - (X1 - S.nose)) / S.nose, 0, 1), u = clamp((X0 + S.tail - x) / S.tail, 0, 1); return hw * Math.sqrt(1 - 0.52 * t * t) * Math.sqrt(1 - 0.30 * u * u); };
  const under = x => { let y = S.low; if (fine) for (const a of S.axle) { const d = Math.abs(x - a); if (d < arch) y = Math.max(y, S.r + Math.sqrt(arch * arch - d * d)); } return Math.max(y, lerp(S.low, S.low + 0.10, smooth((x - X1 + 0.30) / 0.3)), lerp(S.low, S.low + 0.13, smooth((X0 + 0.28 - x) / 0.28))); };
  const lean = (x, y) => { const f = clamp((y - top(X1) + 0.22) / 0.30, 0, 1); return x - (x > X1 - 0.4 ? smooth((x - X1 + 0.4) / 0.4) * 0.10 * f * f : 0) + (x < X0 + 0.25 ? smooth((X0 + 0.25 - x) / 0.25) * 0.05 * clamp((y - 0.75) / 0.3, 0, 1) : 0); };      // (the nose leans back over its chin, the tail a little)
  const SIDE = fine ? [[0, 0, 0], [0.86, 0, 0], [0.955, 0, 0.025], [0.985, 0, 0.09], [1, 0.30, 0.03], [0.998, 0.62, 0], [0.985, 1, -0.15], [0.966, 1, -0.085], [0.925, 1, -0.022], [0.84, 1, 0.004], [0.45, 1, 0.020], [0, 1, 0.026]] : [[0.9, 0, 0], [0.99, 0, 0.10], [1, 0.5, 0], [0.98, 1, -0.10], [0.86, 1, 0], [0, 1, 0.024]];
  const sill = fine ? 3 : 1, nS = SIDE.length;
  const skin = (x, j, s, off = 0) => {                                                             // a point of the skin: x, how far along the half outline (a real number), which side, how far out of it
    const w = wide(x), y0 = under(x), y1 = top(x), i = clamp(Math.floor(j), 0, nS - 2), t = j - i, A = SIDE[i], B = SIDE[i + 1], h = clamp((y1 - y0) / 0.42, 0.2, 1), ya = lerp(y0, y1, A[1]) + A[2] * h, yb = lerp(y0, y1, B[1]) + B[2] * h, z = lerp(A[0], B[0], t) * w, y = lerp(ya, yb, t); let dz = (B[0] - A[0]) * w, dy = yb - ya; const l = Math.hypot(dz, dy) || 1; dz /= l; dy /= l; return [lean(x, y), y - dz * off, s * (z + dy * off)];
  };
  const xs = new Set([X0, X0 + 0.05, X0 + 0.14, X0 + 0.30, X1, X1 - 0.05, X1 - 0.13, X1 - 0.25, X1 - 0.42]); if (fine) { for (let x = X0 + 0.55; x < X1 - 0.5; x += 0.45) xs.add(+x.toFixed(3)); } else { for (const d of [0.05, 0.14]) xs.delete(X0 + d); for (const d of [0.05, 0.13, 0.42]) xs.delete(X1 - d); for (const x of [-0.4, gx1, Math.max(gx0, X0 + 0.42)]) xs.add(x); }
  if (fine) for (const a of S.axle) for (let i = 0; i <= 8; i++) xs.add(+(a - Math.cos(i / 8 * Math.PI) * arch * (i % 8 ? 1 : 1.0005)).toFixed(4));
  let X = [...xs].sort((a, b) => a - b); X = X.filter((x, i) => !i || x - X[i - 1] > 0.012 || S.axle.some(a => Math.abs(Math.abs(x - a) - arch) < 0.002)); const bedX = S.bed ? X.concat(S.bed).sort((a, b) => a - b) : X;
  for (const s of [1, -1]) {
    const rows = j0 => (S.bed ? bedX : X).map(x => SIDE.slice(j0[0], j0[1] + 1).map((_, j) => skin(x, j + j0[0], s)));
    net(rows([sill, S.bed ? nS - 3 : nS - 1]), C.paint, 1, s > 0); net(rows([0, sill]), C.trim, 0, s > 0);
    if (S.bed) { const j0 = nS - 3; net(bedX.map(x => [skin(x, j0, s), skin(x, nS - 2, s), skin(x, nS - 1, s)]), C.paint, 1, s > 0, i => bedX[i] < S.bed[0] - 1e-6 || bedX[i + 1] > S.bed[1] + 1e-6); }
    /* its two ends: a flat face over each */
    for (const e of [1, -1]) { const x = e > 0 ? X1 : X0, r = SIDE.map((_, j) => skin(x, j, s)); net([r.map(p => [p[0], p[1], 0]), r], C.paint, 1, (s > 0) !== (e > 0)); }
  }
  if (S.bed) {                                                                                     // the open bed: its floor, its inner walls, the cap of its rails
    const [a, b] = S.bed, y = top(a), f = y - 0.46, z = hw * 0.80, q = [[a, z], [b, z], [b, -z], [a, -z]]; flat(q.map(([x, w]) => [x, f, w]), C.bed, 0); for (let i = 0; i < 4; i++) { const [x0, z0] = q[i], [x1, z1] = q[(i + 1) % 4]; flat([[x1, f, z1], [x0, f, z0], [x0, y + 0.004, z0], [x1, y + 0.004, z1]], C.bed, 0); }
    for (const s of [1, -1]) flat([[a, y + 0.006, s * z], [b, y + 0.006, s * z], [b, y + 0.006, s * hw * 0.86], [a, y + 0.006, s * hw * 0.86]].map((p, i, L) => (s > 0 ? L[3 - i] : p)), C.trim, 0);
  }
  /* the glasshouse: paint; its windows a centimetre out of it */
  const F = fine ? [0, 0.35, 0.7, 0.92, 1] : [0, 0.65, 1], house = (x, f, s, off = 0) => { const yb = top(x) - 0.01, yt = Math.max(yb, roof(x)), wb = wide(x) * 0.915, w = lerp(wb, Math.min(wb, S.cabin + (yt < yb + 0.1 ? 0.06 : 0)), Math.max(0, f) ** 1.5); return [x, lerp(yb, yt, f), s * (w + off)]; };
  const gn = fine ? 15 : 6, gx = Array.from({ length: gn + 1 }, (_, i) => lerp(gx0, gx1, i / gn)), crown = (x, z) => roof(x) + 0.018 * Math.max(0, 1 - (z / S.cabin) ** 2);
  for (const s of [1, -1]) net(gx.map(x => [...F.map(f => house(x, f, s)), [x, crown(x, S.cabin * 0.55), s * S.cabin * 0.55], [x, crown(x, 0), 0]]), C.paint, 1, s > 0);
  const pane = (xr, xf, f0, f1, s, col = C.glass, own = -1, off = 0.010) => { const m = fine ? 4 : 2, H = fine ? [0, 1, 2, 3].map(j => lerp(f0, f1, j / 3)) : [f0, F[1], f1]; net(Array.from({ length: m + 1 }, (_, i) => H.map(f => house(lerp(xr(f), xf(f), i / m), f, s, off + (fine ? 0 : 0.012)))), col, own, s > 0); };
  /* where the windscreen's edge runs at a height f of the side */
  const A = f => { const h = lerp(top(gx1), Math.max(...S.roof.map(p => p[1])), 0.12 + 0.80 * f); let a = 0, b = gx1; for (let i = 0; i < 24; i++) { const m = (a + b) / 2; if (roof(m) > h) a = m; else b = m; } return a - 0.10; };
  for (const s of [1, -1]) {
    const [b, c] = S.doors, t = 0.045, R = f => lerp(S.back[0], S.back[1], f);
    pane(() => b + t, A, 0.05, 0.89, s); if (c !== null) { pane(() => c + 0.04 + 0.10 * 0, () => b - t, 0.05, 0.90, s); pane(R, () => c - 0.03, 0.05, 0.84, s); } else pane(R, () => b - t, 0.05, 0.89, s);
    if (fine) pane(() => b - t, () => b + t, 0.04, 0.92, s, C.trim, 0, 0.011); if (fine && c !== null) pane(() => c - 0.03, () => c + 0.04, 0.05, 0.88, s, C.trim, 0, 0.011);
    if (fine) pane(f => S.back[0] - 0.02, f => A(0.05) + 0.03, -0.02, 0.055, s, C.trim, 0, 0.012);
  }
  const sheet = (x0, x1, w0, w1) => { const m = fine ? 5 : 3, n = fine ? 3 : 1; for (const s of [1, -1]) net(Array.from({ length: m + 1 }, (_, i) => { const x = lerp(x0, x1, i / m), w = lerp(w0, w1, i / m); return Array.from({ length: n + 1 }, (_, j) => { const z = w * (1 - j / n); return [x, crown(x, z) + (fine ? 0.009 : 0.022), s * z]; }); }), C.glass, -1, s > 0); };
  const peak = S.roof.reduce((a, p) => (p[1] > a[1] ? p : a)), f1 = S.roof.length; sheet(S.roof[f1 - 3][0] + 0.06, gx1 - 0.05, S.cabin - 0.05, wide(gx1) * 0.80); void peak;
  { const r0 = S.roof[0][0] + (S.bed ? 0.012 : 0.05), r1 = S.roof[2][0] - (S.bed ? 0.06 : k ? 0.03 : 0.05); sheet(r0, r1, wide(gx0) * (S.bed ? 0.66 : 0.76), S.cabin - 0.07); }
  /* on the nose and the tail */
  const patch = (x0, x1, j0, j1, s, col, own, off, n = 2) => { const m = fine ? 3 : 2; net(Array.from({ length: m + 1 }, (_, i) => Array.from({ length: n + 1 }, (_, j) => skin(lerp(x0, x1, i / m), lerp(j0, j1, j / n), s, off + (fine ? 0 : 0.022)))), col, own, s > 0); };
  const face = (e, z0, z1, y0, y1, col, own, off = 0.006, in0 = 0) => { const at = y => lean(e > 0 ? X1 : X0, y) + e * off, q = [[at(y0), y0, z0 + in0], [at(y0), y0, z1 - in0], [at(y1), y1, z1], [at(y1), y1, z0]]; flat(e > 0 ? [q[1], q[0], q[3], q[2]] : q, col, own); };
  const J = y => { const x = X1 - 0.18, y0 = under(x), y1 = top(x); let a = 0, b = nS - 1; for (let i = 0; i < 24; i++) { const m = (a + b) / 2; if (skin(x, m, 1)[1] < y) a = m; else b = m; } void y0; void y1; return a; }, JT = y => { let a = 0, b = nS - 1; for (let i = 0; i < 24; i++) { const m = (a + b) / 2; if (skin(X0 + 0.12, m, 1)[1] < y) a = m; else b = m; } return a; };
  const [, hh, hr] = S.head, hy = lampAt(S), [ty, th, tr] = S.rear, wn = wide(X1), wt = wide(X0), [g0, g1, gw, gb] = S.grille;
  for (const s of [1, -1]) {
    patch(X1 - hr, X1 - 0.012, J(hy - hh / 2), J(hy + hh / 2), s, C.lens, -1, 0.012); face(1, s > 0 ? wn * 0.66 : -wn * 0.985, s > 0 ? wn * 0.985 : -wn * 0.66, hy - hh * 0.42, Math.min(hy + hh * 0.42, top(X1) - 0.03), C.lens, -1, 0.006);
    if (fine) { patch(X1 - hr * 0.62, X1 - 0.05, J(hy - hh * 0.22), J(hy + hh * 0.22), s, C.bowl, -1, 0.017); face(1, s > 0 ? wn * 0.66 : -wn * 0.90, s > 0 ? wn * 0.90 : -wn * 0.66, Math.max(S.low + 0.16, g0 - 0.03), Math.max(S.low + 0.25, g0 + 0.06), C.trim, 0, 0.006); }
    patch(X0 + 0.012, X0 + tr, JT(ty - th / 2), JT(Math.min(ty + th / 2, top(X0 + 0.12) - 0.02)), s, C.red, -1, 0.012); face(-1, s > 0 ? wt * 0.60 : -wt * 0.985, s > 0 ? wt * 0.985 : -wt * 0.60, ty - th / 2, Math.min(ty + th / 2, top(X0) - 0.02), C.red, -1, 0.006);
  }
  face(1, -gw * hw * 1.1, gw * hw * 1.1, g1 - 0.02, Math.min(g1 + 0.10, top(X1) - 0.045), C.trim, 0, 0.006); face(1, -gb * hw * 1.3, gb * hw * 1.3, g0 - 0.06, g0 + 0.10, C.trim, 0, 0.006, 0.05); face(1, -0.15, 0.15, g0 + 0.13, g0 + 0.13 + 0.10, C.plate, 0, 0.010);
  face(-1, -0.155, 0.155, ty - th / 2 - (S.bed ? 0.22 : 0.10), ty - th / 2 + (S.bed ? -0.07 : 0.05), C.plate, 0, 0.010); face(-1, -wt * 0.80, wt * 0.80, S.low + 0.15, S.low + 0.27, C.trim, 0, 0.006);
  /* the wheels: a tyre with a round shoulder, ten bright and dark sectors for its spokes, the dark well behind */
  if (!fine) for (const a of S.axle) for (const s of [1, -1]) for (const [r, col, off] of [[S.r + 0.045, C.tyre, 0.006], [S.r * 0.66, C.rim, 0.012]]) { const z = s * (hw + off), at = P.length / 3; for (let i = 0; i < 9; i++) { const t = i / 9 * 2 * Math.PI; P.push(a + Math.cos(t) * r, S.r + Math.sin(t) * r, z); N.push(0, 0, s); K.push(...col); O.push(0); } for (let i = 1; i < 8; i++) I.push(at, at + (s > 0 ? i : i + 1), at + (s > 0 ? i + 1 : i)); }
  const seg = 16; if (fine) for (const a of S.axle) for (const s of [1, -1]) {
    const zo = s * (hw - 0.035), zi = s * (hw - 0.26), ring = (r, z) => Array.from({ length: seg + 1 }, (_, i) => { const t = i / seg * 2 * Math.PI; return [a + Math.cos(t) * r, S.r + Math.sin(t) * r, z]; });
    const R = S.r; net([ring(R, zi), ring(R, zo - s * 0.035), ring(R * 0.965, zo - s * 0.008), ring(R * 0.72, zo)], C.tyre, 0, s < 0);
    net([ring(R * 0.5, zi), ring(R, zi)], C.tyre, 0, s < 0);
    const rim = ring(R * 0.72, zo - s * 0.004), mid = ring(R * 0.17, zo - s * 0.022); for (let i = 0; i < seg; i++) flat(s > 0 ? [mid[i], rim[i], rim[i + 1], mid[i + 1]] : [mid[i + 1], rim[i + 1], rim[i], mid[i]], i % 3 < 2 ? C.rim : C.hub, 0);
    { const c = [a, S.r, zo - s * 0.018]; for (let i = 0; i < seg; i += 2) flat(s > 0 ? [c, mid[i], mid[i + 1], mid[(i + 2) % seg]] : [c, mid[(i + 2) % seg], mid[i + 1], mid[i]], C.rim, 0); }
  }
  if (fine) for (const a of S.axle) { const z = hw - 0.10, y1 = S.r + arch - 0.012, y0 = S.low; for (const [x0, x1] of [[a - arch + 0.004, a + arch - 0.004]]) { const q = [[x0, z], [x1, z], [x1, -z], [x0, -z]]; for (let i = 0; i < 4; i += 1) { if (i === 0 || i === 2) { const [xa, za] = q[i], [xb, zb] = q[i + 1], zz = Math.sign(za) * (hw - 0.30); flat(i ? [[xa, y0, zz], [xb, y0, zz], [xb, y1, zz], [xa, y1, zz]] : [[xa, y0, zz], [xb, y0, zz], [xb, y1, zz], [xa, y1, zz]], C.well, 0); void zb; } } } }
  if (fine) for (const s of [1, -1]) {                                                             // mirrors, handles, rails
    const mx = gx1 - 0.24, my = top(mx) + 0.10, z0 = wide(mx) * 0.93, B = [[mx + 0.06, my - 0.055, z0], [mx - 0.05, my - 0.055, z0], [mx - 0.05, my + 0.06, z0], [mx + 0.05, my + 0.06, z0]], E = [[mx + 0.035, my - 0.045, z0 + 0.105], [mx - 0.055, my - 0.045, z0 + 0.105], [mx - 0.055, my + 0.05, z0 + 0.105], [mx + 0.02, my + 0.05, z0 + 0.105]], m = p => [p[0], p[1], s * p[2]];
    const L = [...B, B[0]].map(m), R = [...E, E[0]].map(m); net([L, R], C.paint, 1, s < 0); flat((s > 0 ? [E[1], E[0], E[3], E[2]] : [E[0], E[1], E[2], E[3]]).map(m), C.paint, 1);
    for (const x of S.doors.filter(v => v !== null)) { const jy = nS - 5.4; patch(x + 0.09, x + 0.24, jy, jy + 0.20, s, C.paint, 1, 0.020); }
    for (const x of [gx1 - 0.20, S.doors[0], S.bed ? S.bed[1] + 0.06 : S.axle[1] + arch + 0.06]) patch(x - 0.007, x + 0.007, sill + 0.3, nS - 4.2, s, C.trim, 0, 0.005, 9);          // (where the doors shut)
    if (S.rails) { const zr = S.cabin * 0.90, r = gx.filter(x => x > S.roof[2][0] && x < S.roof[5][0]); net(r.map(x => [[x, crown(x, zr) + 0.005, s * (zr - 0.022)], [x, crown(x, zr) + 0.05, s * (zr - 0.018)], [x, crown(x, zr) + 0.05, s * (zr + 0.018)], [x, crown(x, zr) + 0.002, s * (zr + 0.022)]]), C.trim, 0, s < 0 ? false : true); }
  }
  return { position: P, normal: N, color: K, own: O, index: I };
}
