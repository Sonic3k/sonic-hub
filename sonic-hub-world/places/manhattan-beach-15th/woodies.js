/* Wooden-bodied cars of the nineteen-forties, six of them, as they stood in a row on 15th Street on 6/10/2019. Their kinds and colours are those in his pictures; their shapes are of the type,
   no maker's: no name, no badge, a blank plate. A car is a few smooth surfaces — hood, fenders, the side Z(x, y), the upper part U(x, a) — and what lies on them: panels, frames, glass, chrome.
   In a car's own measure x runs forward from the middle between its axles, y up, z to its right; metres. */
const { PI, sin, cos, sqrt, abs, max, min, pow, hypot, sign } = Math;
const clamp = (v, a, b) => max(a, min(b, v)), lerp = (a, b, t) => a + (b - a) * t;
/** a smooth curve through its knots [x, y] (x rising), level past both ends, never past a knot's height between two */
const curve = K => { const n = K.length, m = K.map((_, i) => { if (!i || i === n - 1) return 0; const a = (K[i][1] - K[i - 1][1]) / (K[i][0] - K[i - 1][0]), b = (K[i + 1][1] - K[i][1]) / (K[i + 1][0] - K[i][0]); return a * b <= 0 ? 0 : 2 * a * b / (a + b); });
  if (n > 1) { m[0] = (K[1][1] - K[0][1]) / (K[1][0] - K[0][0]); m[n - 1] = (K[n - 1][1] - K[n - 2][1]) / (K[n - 1][0] - K[n - 2][0]); }
  return x => { if (x <= K[0][0]) return K[0][1]; if (x >= K[n - 1][0]) return K[n - 1][1]; let i = 0; while (x > K[i + 1][0]) i++; const h = K[i + 1][0] - K[i][0], t = (x - K[i][0]) / h, t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * K[i][1] + (t3 - 2 * t2 + t) * h * m[i] + (3 * t2 - 2 * t3) * K[i + 1][1] + (t3 - t2) * h * m[i + 1]; }; };
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], unit = a => { const l = hypot(...a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };

/** one material's skin: points, normals, places on the texture, colours */
export class Skin {
  constructor() { this.p = []; this.n = []; this.t = []; this.c = []; this.i = []; }
  at(p, n, t, c) { this.p.push(...p); this.n.push(...n); this.t.push(...t); this.c.push(...c); return this.p.length / 3 - 1; }
  get empty() { return !this.i.length; }
}

/** a car's workshop: every shape goes through `M`, the car's place in the street, into the skins of `S` */
class Shop {
  constructor(S, at, turn) { this.S = S; this.o = at; this.a = [cos(turn), sin(turn)]; }                                    // turn: which way its nose looks, radians from +x towards +z
  put([x, y, z]) { const [c, s] = this.a; return [this.o[0] + x * c - z * s, this.o[1] + y, this.o[2] + x * s + z * c]; }
  way([x, y, z]) { const [c, s] = this.a; return [x * c - z * s, y, x * s + z * c]; }
  /** a surface f(u, v), smooth; `out(p)`: a way roughly outward there */
  grid(k, f, nu, nv, col, out, { uv = null, hard = false } = {}) {
    const P = []; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) P.push(f(i / nu, j / nv)); const W = nu + 1, S = this.S[k], id = (i, j) => j * W + i;
    const N = P.map((p, q) => { const i = q % W, j = (q / W) | 0; let a = sub(P[id(min(nu, i + 1), j)], P[id(max(0, i - 1), j)]), b = sub(P[id(i, min(nv, j + 1))], P[id(i, max(0, j - 1))]); if (hypot(...a) < 1e-5) { const j2 = j < nv / 2 ? j + 1 : j - 1; a = sub(P[id(min(nu, i + 1), j2)], P[id(max(0, i - 1), j2)]); } if (hypot(...b) < 1e-5) { const i2 = i < nu / 2 ? i + 1 : i - 1; b = sub(P[id(i2, min(nv, j + 1))], P[id(i2, max(0, j - 1))]); } return unit(cross(a, b)); });
    let s = 0; P.forEach((p, q) => { s += dot(N[q], out(p)); }); const f_ = s < 0 ? -1 : 1, base = S.p.length / 3;
    P.forEach((p, q) => { const u = (q % W) / nu, v = ((q / W) | 0) / nv; S.at(this.put(p), this.way(N[q].map(e => e * f_)), uv ? uv(p, u, v) : [u, v], col); });
    for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = base + id(i, j), b = a + 1, c = a + W, d = c + 1; if (f_ > 0) S.i.push(a, b, d, a, d, c); else S.i.push(a, d, b, a, c, d); }
  }
  /** a strip of width w, h proud of a surface g(a, b) → point, along the path [a, b] … on it; `out` as above */
  strip(k, g, path, w, h, col, out, step = 0.08) {
    const Q = []; for (let i = 0; i + 1 < path.length; i++) { const A = path[i], B = path[i + 1], n = max(1, Math.ceil(hypot(...sub(g(...A), g(...B))) / step)); for (let q = 0; q < n; q++) Q.push([lerp(A[0], B[0], q / n), lerp(A[1], B[1], q / n)]); } Q.push(path[path.length - 1]);
    const e = 0.004, P = Q.map(q => g(...q)), S = this.S[k]; let L = 0; const R = P.map((p, i) => {
      if (i) L += hypot(...sub(p, P[i - 1])); const t = unit(sub(P[min(P.length - 1, i + 1)], P[max(0, i - 1)])); let n = unit(cross(sub(g(Q[i][0] + e, Q[i][1]), g(Q[i][0] - e, Q[i][1])), sub(g(Q[i][0], Q[i][1] + e), g(Q[i][0], Q[i][1] - e)))); if (dot(n, out(p)) < 0) n = n.map(v => -v);
      const s = unit(cross(n, t)), m = (a, b) => [0, 1, 2].map(q => p[q] + s[q] * a + n[q] * b); return { L, n, s, c: [m(-w / 2, -0.004), m(-w / 2, h * 0.7), m(-w / 2 + h * 0.5, h), m(w / 2 - h * 0.5, h), m(w / 2, h * 0.7), m(w / 2, -0.004)] }; });
    const face = (a, b, nn, v0, v1) => { let last = null; for (const r of R) { const n = this.way(unit(nn(r))), u = r.L / 0.6, i0 = S.at(this.put(r.c[a]), n, [u, v0], col), i1 = S.at(this.put(r.c[b]), n, [u, v1], col); if (last) { const p0 = r === R[0] ? null : 1; if (p0) { const x = S.p.slice(3 * last[0], 3 * last[0] + 3), y = S.p.slice(3 * last[1], 3 * last[1] + 3), z = S.p.slice(3 * i0, 3 * i0 + 3), c = cross(sub(y, x), sub(z, x)); if (dot(c, n) > 0) S.i.push(last[0], last[1], i0, last[1], i1, i0); else S.i.push(last[0], i0, last[1], last[1], i0, i1); } } last = [i0, i1]; } };
    const neg = r => r.s.map(v => -v), mix = (a, b) => r => [0, 1, 2].map(q => a(r)[q] + b(r)[q]), n_ = r => r.n, s_ = r => r.s; face(0, 1, neg, 0, 0.1); face(1, 2, mix(neg, n_), 0.1, 0.2); face(2, 3, n_, 0.2, 0.8); face(3, 4, mix(s_, n_), 0.8, 0.9); face(4, 5, s_, 0.9, 1);
  }
  /** a round bar of radius r (or [ry, rz]) along a path of points */
  bar(k, path, r, col, n = 8, close = false) {
    const m = path.length, rr = typeof r === 'function' ? r : () => r; this.grid(k, (u, v) => { const i = min(m - 1, Math.round(v * (m - 1))), p = path[i], a = path[close ? (i + m - 2) % (m - 1) : max(0, i - 1)], b = path[close ? (i + 1) % (m - 1) : min(m - 1, i + 1)], t = unit(sub(b, a)); let s = cross(t, abs(t[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0]); s = unit(s); const w = cross(s, t), q = rr(i / (m - 1)), an = u * 2 * PI; return [0, 1, 2].map(e => p[e] + s[e] * cos(an) * q + w[e] * sin(an) * q); }, n, m - 1, col, () => [0, 0, 0]); this.fix(k, path, n);
  }
  /** a bar's skin turned outward (its middle is the path) */
  fix(k, path, n) { const S = this.S[k], cnt = (n + 1) * path.length, b = S.p.length / 3 - cnt; let s = 0; for (let i = 0; i < cnt; i++) { const j = (i / (n + 1)) | 0, c = this.put(path[j]); for (let e = 0; e < 3; e++) s += S.n[3 * (b + i) + e] * (S.p[3 * (b + i) + e] - c[e]); } if (s < 0) { for (let i = 3 * b; i < S.n.length; i++) S.n[i] *= -1; const f = n * (path.length - 1) * 6, q = S.i.length - f; for (let i = q; i < S.i.length; i += 3) { const v = S.i[i]; S.i[i] = S.i[i + 1]; S.i[i + 1] = v; } } }
  /** a turned shape: its profile [r, along] about an axis through c, `ax` the way outward along it */
  turned(k, prof, c, ax, col, n = 28) { const [s, w] = abs(ax[1]) > 0.9 ? [[1, 0, 0], [0, 0, 1]] : [unit(cross(ax, [0, 1, 0])), null], t = w || unit(cross(s, ax)); this.grid(k, (u, v) => { const i = min(prof.length - 1, Math.round(v * (prof.length - 1))), [r, l] = prof[i], a = u * 2 * PI; return [0, 1, 2].map(e => c[e] + ax[e] * l + (s[e] * cos(a) + t[e] * sin(a)) * r); }, n, prof.length - 1, Array.isArray(col[0]) ? col[0] : col, p => sub(p, [0, 1, 2].map(e => c[e] - ax[e] * 0.05))); }
  /** a cushion: a box with round edges, turned `tilt` about z */
  soft(k, c, h, col, tilt = 0, e = 0.35, n = 12) { const [ct, st] = [cos(tilt), sin(tilt)], q = (v, p) => sign(v) * pow(abs(v), p); this.grid(k, (u, v) => { const a = u * 2 * PI, b = (v - 0.5) * PI, x = q(cos(b), e) * q(cos(a), e) * h[0], z = q(cos(b), e) * q(sin(a), e) * h[2], y = q(sin(b), e) * h[1]; return [c[0] + x * ct - y * st, c[1] + x * st + y * ct, c[2] + z]; }, n * 2, n, col, p => sub(p, c), { uv: p => [p[2] / 0.5, (p[0] + p[1]) / 0.5] }); }
}
export { Shop, curve, clamp, lerp, PI, sin, cos, sqrt, abs, max, min, pow, hypot, sign };
