"""The decks as the page builds them (engine/world/tilework.js, "structures"), rebuilt from the tiles' own 'f' entries,
for the bake's audits: what a ray straight down finds under a wheel, as the checks' kerb loop asks it of three.js
(places/south-bay/checks.mjs: from the roof's height down 1.7 m; the first face hit; a face is hit only from the side
it faces — the materials are one-sided). Only what faces up is kept: the deck's top, a parapet's top and its sloping
inner face. Heights as the page has them: the bake's height − 0.008 m (Y.street + 0.012), 0.03 m more where bit 2
(value 4) says the deck is raised over another's.

Kept in step with tilework.js by hand: if the page changes how it draws a deck, this changes with it."""
import math, collections

T = 500.0
Y_STREET = -0.02
CELL = 10.0


def _quad(out, tag, p0, p1, p2, p3, nx, ny, nz):
    """tilework.js quad(): two triangles wound to face (nx, ny, nz) as the page decides it (from 0 1 2, or 0 2 3 where
    0 1 2 has no area) — each triangle kept as the page winds it, whichever way that makes it face"""
    def side(a, b, c):
        ux, uy, uz = c[0] - a[0], c[1] - a[1], c[2] - a[2]; vx, vy, vz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
        X, Y, Z = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        return X * nx + Y * ny + Z * nz, math.sqrt(X * X + Y * Y + Z * Z)
    s012 = side(p0, p1, p2); facing = (s012[0] if s012[1] > 1e-6 else side(p0, p2, p3)[0]) >= 0
    P = (p0, p1, p2, p3)
    order = (0, 2, 1, 0, 3, 2) if facing else (0, 1, 2, 0, 2, 3)
    for t in range(2):
        a, b, c = P[order[3 * t]], P[order[3 * t + 1]], P[order[3 * t + 2]]
        # three.js: the front face is counter-clockwise seen from the front; its normal is (b − a) × (c − a)
        ny_ = (b[2] - a[2]) * (c[0] - a[0]) - (b[0] - a[0]) * (c[2] - a[2])
        if ny_ > 1e-9: out.append((tag, a, b, c))      # facing up: a ray straight down can hit it


def surfaces(tiles):
    """{(ti, tj): t} → [(tag, a, b, c)] of the faces of the decks a ray down can hit; tag (what, kind, wl+wr, i)"""
    out = []
    for (ti, tj), t in tiles.items():
        ox, oz = ti * T, tj * T
        for fi, f in enumerate(t.get('f', ())):
            kind, wl, wr, lanes = f[0], f[2] / 10, f[3] / 10, f[4]; n = (len(f) - 6) >> 2
            if n < 2: continue
            X = [f[6 + 4 * i] / 10 + ox for i in range(n)]; Z = [f[7 + 4 * i] / 10 + oz for i in range(n)]
            FL = [f[9 + 4 * i] for i in range(n)]
            H = [f[8 + 4 * i] / 100 + Y_STREET + 0.012 + (0.03 if FL[i] & 4 else 0) for i in range(n)]
            F = [v & 255 for v in FL]; WL = [wl - ((v >> 8) & 255) / 10 for v in FL]; WR = [wr - ((v >> 16) & 255) / 10 for v in FL]
            RX, RZ = [0.0] * n, [0.0] * n
            for i in range(n):
                a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(X[b] - X[a], Z[b] - Z[a]) or 1
                RX[i] = -(Z[b] - Z[a]) / l; RZ[i] = (X[b] - X[a]) / l
            at = lambda i, o: (X[i] + RX[i] * o, Z[i] + RZ[i] * o)
            ph = lambda i: (lambda v: 0 if v < 0.05 else v)(0.86 * max(0, min(1, (H[i] - Y_STREET - 0.25) / 0.75)))
            for i in range(n - 1):
                j = i + 1; hide = (F[i] & 8) and (F[j] & 8)
                if not hide:
                    l0, l1, r0, r1 = at(i, -WL[i]), at(j, -WL[j]), at(i, WR[i]), at(j, WR[j])
                    _quad(out, ('deck', kind, wl + wr, ti, tj, fi, i), (l0[0], H[i], l0[1]), (l1[0], H[j], l1[1]), (r1[0], H[j], r1[1]), (r0[0], H[i], r0[1]), 0, 1, 0)
                for bit, o, oj, s in ((1, -WL[i], -WL[j], -1), (2, WR[i], WR[j], 1)):
                    on = (F[i] & bit) and (F[j] & bit); pa, pb = ph(i), ph(j)
                    if not (on and (pa > 0 or pb > 0)): continue
                    A, B = at(i, o), at(j, oj); C, D = at(i, o - s * 0.45), at(j, oj - s * 0.45); E, G = at(i, o - s * 0.22), at(j, oj - s * 0.22)
                    nx, nz = RX[i] * s, RZ[i] * s
                    tag = ('parapet', kind, wl + wr, ti, tj, fi, i)
                    _quad(out, tag, (C[0], H[i], C[1]), (D[0], H[j], D[1]), (G[0], H[j] + pb, G[1]), (E[0], H[i] + pa, E[1]), -nx * 0.9, 0.42, -nz * 0.9)
                    _quad(out, tag, (E[0], H[i] + pa, E[1]), (G[0], H[j] + pb, G[1]), (B[0], H[j] + pb, B[1]), (A[0], H[i] + pa, A[1]), 0, 1, 0)
    return out


class Down:
    """rays straight down at the decks' up-facing faces"""
    def __init__(self, tiles):
        self.tris = surfaces(tiles); self.grid = collections.defaultdict(list)
        for k, (tag, a, b, c) in enumerate(self.tris):
            x0, x1 = min(a[0], b[0], c[0]), max(a[0], b[0], c[0]); z0, z1 = min(a[2], b[2], c[2]), max(a[2], b[2], c[2])
            for gx in range(int(math.floor(x0 / CELL)), int(math.floor(x1 / CELL)) + 1):
                for gz in range(int(math.floor(z0 / CELL)), int(math.floor(z1 / CELL)) + 1): self.grid[(gx, gz)].append(k)

    def hits(self, x, z):
        """every up-facing face over (x, z): [(y, tag)]"""
        out = []
        for k in self.grid.get((int(math.floor(x / CELL)), int(math.floor(z / CELL))), ()):
            tag, a, b, c = self.tris[k]
            d = (b[2] - c[2]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[2] - c[2])
            if abs(d) < 1e-12: continue
            u = ((b[2] - c[2]) * (x - c[0]) + (c[0] - b[0]) * (z - c[2])) / d; v = ((c[2] - a[2]) * (x - c[0]) + (a[0] - c[0]) * (z - c[2])) / d; w = 1 - u - v
            if u < -1e-7 or v < -1e-7 or w < -1e-7: continue
            out.append((u * a[1] + v * b[1] + w * c[1], tag))
        return out

    def first(self, x, z, top, far):
        """the first face a ray from (x, top, z) straight down meets within `far` → (y, tag) or None"""
        best = None
        for y, tag in self.hits(x, z):
            if top - far <= y <= top and (best is None or y > best[0]): best = (y, tag)
        return best


def wheels(r, D, step=0.5, s_from=2.0):
    """the checks' kerb loop on a route, at its six wheel points every `step` m (the checks look every 3 or 6 m) →
    (n, kerbs [(s, which, off, x, z, rise, tag)], holes [(s, which, off, x, z, gap or None)], decks)
    which: 0 back, 1 front; a kerb: a face 9 cm or more over the wheel's floor; a hole: off the ground (floor > 0.3 m)
    and no deck within 9 cm under the wheel"""
    if not r.get('y'): return 0, [], [], 0
    P = r['pts']; n = len(P) // 2; y = [v / 1000 for v in r['y']]; hd = [v / 1e5 for v in r['hd']]
    g = [(y[min(n - 1, i + 3)] - y[max(0, i - 3)]) / max(1e-6, 0.5 * (min(n - 1, i + 3) - max(0, i - 3))) for i in range(n)]
    kerbs, holes, N, decks = [], [], 0, 0
    k = int(round(s_from / 0.5)); dk = max(1, int(round(step / 0.5)))
    while k < n - 2:
        x, z, h = P[2 * k] / 1000, P[2 * k + 1] / 1000, hd[k]
        fx, fz, nx, nz = math.cos(h), math.sin(h), -math.sin(h), math.cos(h)
        for which, along in ((0, 0.0), (1, 2.775)):
            floor = y[k] + g[k] * along
            for off in (-0.8, 0.0, 0.8):
                px, pz = x + fx * along + nx * off, z + fz * along + nz * off
                hit = D.first(px, pz, floor + 1.5, 1.7); N += 1
                if hit and hit[0] - floor > 0.09: kerbs.append((k * 0.5, which, off, round(px, 2), round(pz, 2), round(hit[0] - floor, 3), hit[1]))
                if floor > 0.3:
                    decks += 1
                    if not hit or hit[0] - floor < -0.09: holes.append((k * 0.5, which, off, round(px, 2), round(pz, 2), None if not hit else round(hit[0] - floor, 3)))
        k += dk
    return N, kerbs, holes, decks
