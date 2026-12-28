"""The decks as the page builds them (engine/world/tilework.js, "structures"), rebuilt from the tiles' own 'f' entries,
for the bake's audits: what a ray straight down finds under a wheel, as the checks' kerb loop asks it of three.js
(places/south-bay/checks.mjs: from the roof's height down 1.7 m; the first face hit; a face is hit only from the side
it faces — the materials are one-sided). Only what faces up is kept: the deck's top, a parapet's top and its sloping
inner face. Heights as the page has them: the bake's height − 0.008 m (Y.street + 0.012), 0.03 m more where bit 2
(value 4) says the deck is raised over another's.

Kept in step with tilework.js by hand: if the page changes how it draws a deck, this changes with it."""
import itertools, math, collections, bisect, json, os

T = 500.0
DEPTH = 1.6               # m: a deck's depth (tilework.js: the soffit 1.6 m under it) — two decks nearer than this are one pavement at two heights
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


def surfaces(tiles, raw=False):
    """{(ti, tj): t} → [(tag, a, b, c)] of the faces of the decks a ray down can hit; tag (what, kind, wl+wr, ti, tj,
    f index, point); raw: at the bake's heights (no −0.008, no 3 cm raise), for comparing decks with each other"""
    out = []
    for (ti, tj), t in tiles.items():
        ox, oz = ti * T, tj * T
        for fi, f in enumerate(t.get('f', ())):
            kind, wl, wr, lanes = f[0], f[2] / 10, f[3] / 10, f[4]; n = (len(f) - 6) >> 2
            if n < 2: continue
            X = [f[6 + 4 * i] / 10 + ox for i in range(n)]; Z = [f[7 + 4 * i] / 10 + oz for i in range(n)]
            FL = [f[9 + 4 * i] for i in range(n)]
            H = [f[8 + 4 * i] / 100 + (0 if raw else Y_STREET + 0.012 + (0.03 if FL[i] & 4 else 0)) for i in range(n)]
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
                    on = ((F[i] & bit) and (F[j] & bit)) or (FL[i] >> (28 if bit == 1 else 29)) & 1; pa, pb = ph(i), ph(j)   # (a rail on a deck's outer edge too: world.py rails_on_outer_edges)
                    if not (on and (pa > 0 or pb > 0)): continue
                    sh = s * 0.45                                                        # (a rail on an outer edge, and since round 7 a parapet too, stands just outside the paving: tilework.js)
                    A, B = at(i, o + sh), at(j, oj + sh); C, D = at(i, o + sh - s * 0.45), at(j, oj + sh - s * 0.45); E, G = at(i, o + sh - s * 0.22), at(j, oj + sh - s * 0.22)
                    nx, nz = RX[i] * s, RZ[i] * s
                    tag = ('parapet', kind, wl + wr, ti, tj, fi, i)
                    _quad(out, tag, (C[0], H[i], C[1]), (D[0], H[j], D[1]), (G[0], H[j] + pb, G[1]), (E[0], H[i] + pa, E[1]), -nx * 0.9, 0.42, -nz * 0.9)
                    _quad(out, tag, (E[0], H[i] + pa, E[1]), (G[0], H[j] + pb, G[1]), (B[0], H[j] + pb, B[1]), (A[0], H[i] + pa, A[1]), 0, 1, 0)
        for e in t.get('x', ()):                                                  # (a rail across a piece's end open to a drop: world.py rails_on_outer_edges; tilework.js t.x)
            ax, az, bx, bz = e[0] / 10 + ox, e[1] / 10 + oz, e[2] / 10 + ox, e[3] / 10 + oz; l = math.hypot(bx - ax, bz - az)
            if l < 0.01: continue
            rx, rz = -(bz - az) / l, (bx - ax) / l; h = e[4] / 100 + (0 if raw else Y_STREET + 0.012); p = 0.86 * max(0, min(1, (h - (0 if raw else Y_STREET) - 0.25) / 0.75))
            if p < 0.05: continue
            tag = ('parapet', -1, 0.0, ti, tj, e[5], -1)
            _quad(out, tag, (ax + rx * 0.45, h, az + rz * 0.45), (bx + rx * 0.45, h, bz + rz * 0.45), (bx + rx * 0.22, h + p, bz + rz * 0.22), (ax + rx * 0.22, h + p, az + rz * 0.22), rx * 0.9, 0.42, rz * 0.9)
            _quad(out, tag, (ax + rx * 0.22, h + p, az + rz * 0.22), (bx + rx * 0.22, h + p, bz + rz * 0.22), (bx, h + p, bz), (ax, h + p, az), 0, 1, 0)
        for c in t.get('d', ()):                                                  # (a crash cushion's barrels: world.py rails_on_outer_edges; tilework.js t.d) — their tops
            h = c[0] / 100 + (0 if raw else Y_STREET + 0.012) + 0.9
            for q in range(1, len(c) - 1, 2):
                x, z = c[q] / 10 + ox, c[q + 1] / 10 + oz; r_ = 0.45
                _quad(out, ('parapet', -2, 0.0, ti, tj, -1, q), (x - r_, h, z - r_), (x + r_, h, z - r_), (x + r_, h, z + r_), (x - r_, h, z + r_), 0, 1, 0)
    for (ti, tj), t in tiles.items():                                                # (xsec: a terminal's paved gore — world.py gore_aprons —, 1 cm under the decks)
        ox, oz = ti * T, tj * T
        for gi, G in enumerate(t.get('ga', ())):
            R_ = [(G[1 + 6 * k] / 10 + ox, G[3 + 6 * k] / 100 + (0 if raw else Y_STREET + 0.012), G[2 + 6 * k] / 10 + oz, G[4 + 6 * k] / 10 + ox, G[6 + 6 * k] / 100 + (0 if raw else Y_STREET + 0.012), G[5 + 6 * k] / 10 + oz) for k in range(G[0])]
            for k, (a, b) in enumerate(zip(R_, R_[1:])):
                _quad(out, ('deck', 1, 0.0, ti, tj, -1 - gi, k), a[0:3], b[0:3], b[3:6], a[3:6], 0, 1, 0)
    return out


def apron_h(a, b, c, d, x, z):
    """(w41) the height at (x, z) of a cell of a paved gore as the page draws it: the triangles a, b, c and a, c, d (its corners (x, z, h): the main road's edge at a row and at the next, the ramp's at the next and at this one). By
    the middle line of the two rows alone — until 28/12 — a gore whose ramp runs a metre lower than its freeway was half a metre off at both its edges: rails stood along it and half of each chevron lay under it"""
    best = None
    for p, q, r in ((a, b, c), (a, c, d)):
        det = (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])
        if abs(det) < 1e-4: continue
        u = ((x - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (z - p[1])) / det; v = ((q[0] - p[0]) * (z - p[1]) - (x - p[0]) * (q[1] - p[1])) / det
        out = max(0.0, -u, -v, u + v - 1.0); h = p[2] + (q[2] - p[2]) * u + (r[2] - p[2]) * v
        if best is None or out < best[0]: best = (out, h)
    H_ = (a[2], b[2], c[2], d[2]); return min(max(H_), max(min(H_), best[1])) if best else sum(H_) / 4


Y_RAISED = {3: 0.12, 5: 0.04}                     # (tilework.js t.w: a walk, an apron; any other kind a median or an island, 0.15; 16 bricks, 17, 18 planted beds at 0.154)
Y_STRIP = {3: 0.12, 5: 0.04, 6: 0.15, 7: 0.15, 8: 0.15}   # (tilework.js t.k: Y.walk, Y.apron, Y.median for the halves of medians, paved, planted, under mulch)


def _tris(poly):
    """a simple polygon → triangles (ear clipping; the outlines are small)"""
    P = list(poly)
    if len(P) > 2 and sum((P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1]) for i in range(len(P))) < 0: P = P[::-1]
    out, guard = [], 0
    while len(P) > 3 and guard < 4000:
        guard += 1; n = len(P)
        for i in range(n):
            a, b, c = P[i - 1], P[i], P[(i + 1) % n]
            if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) <= 1e-12: continue
            if any(_in_tri(q, a, b, c) for q in P if q not in (a, b, c)): continue
            out.append((a, b, c)); del P[i]; break
        else: break
    if len(P) == 3: out.append(tuple(P))
    return out


def _in_tri(q, a, b, c):
    d1 = (q[0] - b[0]) * (a[1] - b[1]) - (a[0] - b[0]) * (q[1] - b[1]); d2 = (q[0] - c[0]) * (b[1] - c[1]) - (b[0] - c[0]) * (q[1] - c[1]); d3 = (q[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (q[1] - a[1])
    return not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0))


def raised(tiles):
    """the ground's raised outlines as the page lays them (tilework.js t.w): walks, aprons, medians and islands →
    [(tag, a, b, c)] flat triangles at their heights, for the kerbs a wheel may meet off the decks"""
    out = []
    for (ti, tj), t in tiles.items():
        for wi, w in enumerate(t.get('w', ())):
            kind, nr = w[0], w[1]; at0 = 2 + 2 * nr; n = (len(w) - at0) >> 1
            if n < 3: continue
            x = z = 0; P = []
            for i in range(n): x += w[at0 + 2 * i]; z += w[at0 + 2 * i + 1]; P.append((x / 100 + ti * T, z / 100 + tj * T))
            y = 0.154 if kind in (16, 17, 18) else Y_RAISED.get(kind, 0.15)
            for a, b, c in _tris(P): out.append((('walk' if kind == 3 else 'apron' if kind == 5 else 'median', kind, 0, ti, tj, wi, 0), (a[0], y, a[1]), (b[0], y, b[1]), (c[0], y, c[1])))
        # the streets' strips beside the roadway (tilework.js t.k): a walk, an apron, half of a paved or planted median —
        # each a ribbon between its left edge (the kerb, A) and its right (B), at the height the page lays it. Left out
        # until 3/12 (final): a planted median along Prairie Ave had a wheel on it in the browser and none here.
        for ki, k in enumerate(t.get('k', ())):
            kind = k[0]
            if kind not in Y_STRIP: continue
            n = (len(k) - 1) >> 2; x = z = 0; A, B = [], []
            for i in range(n): x += k[1 + 4 * i]; z += k[2 + 4 * i]; A.append((x / 100 + ti * T, z / 100 + tj * T)); B.append(((x + k[3 + 4 * i]) / 100 + ti * T, (z + k[4 + 4 * i]) / 100 + tj * T))
            y = Y_STRIP[kind]; tag = ('walk' if kind == 3 else 'apron' if kind == 5 else 'median', kind, 1, ti, tj, ki, 0)
            for i in range(n - 1):
                a, b, c, d = A[i], A[i + 1], B[i + 1], B[i]
                out.append((tag, (a[0], y, a[1]), (b[0], y, b[1]), (c[0], y, c[1]))); out.append((tag, (a[0], y, a[1]), (c[0], y, c[1]), (d[0], y, d[1])))
        # the walks' round corners (tilework.js t.c): an outline at the walk's height
        for ci, c in enumerate(t.get('c', ())):
            nk, n = c[0], (len(c) - 1) >> 1
            if n < 3 or nk < 2: continue
            x = z = 0; P = []
            for i in range(n): x += c[1 + 2 * i]; z += c[2 + 2 * i]; P.append((x / 100 + ti * T, z / 100 + tj * T))
            for a, b, q in _tris(P): out.append((('corner', 3, 2, ti, tj, ci, 0), (a[0], Y_STRIP[3], a[1]), (b[0], Y_STRIP[3], b[1]), (q[0], Y_STRIP[3], q[1])))
    return out


class Down:
    """rays straight down at the decks' up-facing faces"""
    def __init__(self, tiles, raw=False, ground=False):
        self.tris = surfaces(tiles, raw) + (raised(tiles) if ground else []); self.grid = collections.defaultdict(list)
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


# the wheels' points and the rise that is a kerb: the ONE place the browser's check reads too (tools/route-feel.json `wheels`)
WHEELS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tools', 'route-feel.json')))['wheels']


def wheels(r, D, step=0.5, s_from=2.0, skip=None):
    """the checks' kerb loop on a route, at its six wheel points every `step` m (the checks look every 3 or 6 m) →
    (n, kerbs [(s, which, off, x, z, rise, tag)], holes [(s, which, off, x, z, gap or None)], decks)
    which: 0 back, 1 front; a kerb: a face 9 cm or more over the wheel's floor; a hole: off the ground (floor > 0.3 m)
    and no deck within 9 cm under the wheel"""
    P = r['pts']; n = len(P) // 2; hd = [v / 1e5 for v in r['hd']]
    y = [v / 1000 for v in r['y']] if r.get('y') else [0.0] * n                    # (a route with no heights lies on the ground, at 0, as the page reads it — drive.js readRoute; until 3/12 such a
                                                                                    #  route was not looked at at all, and a wheel on a planted median along Prairie Ave went unseen)
    g = [(y[min(n - 1, i + 3)] - y[max(0, i - 3)]) / max(1e-6, 0.5 * (min(n - 1, i + 3) - max(0, i - 3))) for i in range(n)]
    kerbs, holes, N, decks = [], [], 0, 0
    k = int(round(s_from / 0.5)); dk = max(1, int(round(step / 0.5)))
    while k < n - 2:
        x, z, h = P[2 * k] / 1000, P[2 * k + 1] / 1000, hd[k]
        fx, fz, nx, nz = math.cos(h), math.sin(h), -math.sin(h), math.cos(h)
        for which, along in enumerate(WHEELS['along']):
            floor = y[k] + g[k] * along
            for off in WHEELS['off']:
                px, pz = x + fx * along + nx * off, z + fz * along + nz * off
                if skip and skip(px, pz): continue                                  # (a site built by hand: its own floors, not the tiles')
                hit = D.first(px, pz, floor + WHEELS['from'], WHEELS['reach']); N += 1
                if hit and hit[0] - floor > WHEELS['rise']: kerbs.append((k * 0.5, which, off, round(px, 2), round(pz, 2), round(hit[0] - floor, 3), hit[1]))
                if floor > 0.3:
                    decks += 1
                    if not hit or hit[0] - floor < -0.09: holes.append((k * 0.5, which, off, round(px, 2), round(pz, 2), None if not hit else round(hit[0] - floor, 3)))
        k += dk
    return N, kerbs, holes, decks


# ── the bake's audits of the decks over the whole map (data/world.py main: index.json `decks`) ─────────────────────────
def _pieces(tiles, PIECES):
    """the deck pieces as the tiles hold them: [{rid, X, Z, H (the bake's), F, WL, WR, RX, RZ, n}] (PIECES: (tile, f index, road id))"""
    out = []
    for (ti, tj), fi, rid in PIECES:
        t = tiles.get((ti, tj))
        if t is None or fi >= len(t.get('f', ())): continue
        f = t['f'][fi]; n = (len(f) - 6) >> 2
        if n < 2: continue
        X = [f[6 + 4 * i] / 10 + ti * T for i in range(n)]; Z = [f[7 + 4 * i] / 10 + tj * T for i in range(n)]; FL = [f[9 + 4 * i] for i in range(n)]
        RX, RZ = [0.0] * n, [0.0] * n
        for i in range(n):
            a, b = max(0, i - 1), min(n - 1, i + 1); l = math.hypot(X[b] - X[a], Z[b] - Z[a]) or 1; RX[i] = -(Z[b] - Z[a]) / l; RZ[i] = (X[b] - X[a]) / l
        out.append(dict(rid=rid, key=(ti, tj, fi), X=X, Z=Z, H=[f[8 + 4 * i] / 100 for i in range(n)], F=[v & 255 for v in FL], n=n, RX=RX, RZ=RZ,
                        WL=[f[2] / 10 - ((v >> 8) & 255) / 10 for v in FL], WR=[f[3] / 10 - ((v >> 16) & 255) / 10 for v in FL]))
    return out


def _unit(x, z):
    l = math.hypot(x, z) or 1e-9; return x / l, z / l


def _places(found, R=20.0):
    """[(x, z, …)] → one per place: the first of each cluster within R m, with how many it stands for"""
    out = []
    for q in found:
        for o in out:
            if math.hypot(o[0][0] - q[0], o[0][1] - q[1]) < R: o[1] += 1; break
        else: out.append([q, 1])
    return out


def audits(tiles, PIECES, roads, height, CLEAR=6.6, HT_UP=0.25):
    """the decks' audits → {name: [[x, z, …], …]} (each a place; see the names). roads: the world's road records with their
    final profiles (`hp`); height(hp, d)"""
    P = _pieces(tiles, PIECES); D = Down(tiles, raw=True)
    PIECE_RID.clear(); PIECE_RID.update({(ti, tj, fi): rid for (ti, tj), fi, rid in PIECES})
    rmap = {r['id']: r for r in roads}
    snode = collections.defaultdict(set)
    for r in roads:
        if r.get('struct'):
            for nd in r['nd']: snode[nd].add(r['id'])
    nb = collections.defaultdict(set)
    for ids in snode.values():
        for a in ids: nb[a] |= ids
    def joined(a, b):                                                              # (sharing a node, or through one or two ways between: a ramp the map cuts into three ways)
        return b in nb[a] or any(b in nb[c] or any(b in nb[e] for e in nb[c]) for c in nb[a])
    def one_road(a, b):                                                            # (two freeway ways of one ref: one road's carriageways — where the map draws them overlapping they are one pavement)
        ra, rb = rmap.get(a), rmap.get(b)
        return bool(ra and rb and ra['cls'] == rb['cls'] == 'motorway' and ra['tg'].get('ref') and ra['tg'].get('ref') == rb['tg'].get('ref'))
    def covered(x, z, y, tol=0.10):
        return any(t[0] == 'deck' and abs(h - y) <= tol for h, t in D.hits(x, z))
    res = collections.OrderedDict()
    # 1. decks that meet with a gap: at every joint where two pieces meet end to end (a way cut by a tile's edge, or ways
    #    the map joins at a node, going on one from the other), points across both (0.5 m in from their edges) just
    #    either side of the joint's middle cross-section; where a piece leaves another at a node within it, points just
    #    behind its start; where a stretch of a deck is not drawn (bit 3: inside a wider one), points across it — each
    #    must have a deck under it at its height (within 0.10 m). And a piece whose cross-sections cross (folds over itself)
    grid = collections.defaultdict(list)
    for pi, p in enumerate(P):
        for i in range(p['n']): grid[(round(p['X'][i] * 5), round(p['Z'][i] * 5))].append((pi, i))
    def near_pts(x, z):
        k = (round(x * 5), round(z * 5))
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1):
                for pi, i in grid.get((k[0] + dx, k[1] + dz), ()):
                    if math.hypot(P[pi]['X'][i] - x, P[pi]['Z'][i] - z) <= 0.15: yield pi, i
    gaps, folds, seen = [], [], set()
    def sweep(x0, z0, u, L, R, y, ts):
        nx, nz = -u[1], u[0]; bad = []
        if y <= HT_UP: return bad                                                    # (on the ground: what is under a wheel there is the street's own surface)
        o = -L + 0.5
        while o <= R - 0.5 + 1e-9:
            for t in ts:
                x, z = x0 + u[0] * t + nx * o, z0 + u[1] * t + nz * o
                if not covered(x, z, y): bad.append((round(x, 2), round(z, 2)))
            o += 0.2
        return bad
    for pi, p in enumerate(P):
        n = p['n']
        for e in (0, n - 1):
            x, z, y = p['X'][e], p['Z'][e], p['H'][e]
            o_ = _unit(p['X'][e] - p['X'][e - 1], p['Z'][e] - p['Z'][e - 1]) if e else _unit(p['X'][0] - p['X'][1], p['Z'][0] - p['Z'][1])   # (out of the piece)
            Lo, Ro = (p['WL'][e], p['WR'][e]) if e else (p['WR'][e], p['WL'][e])   # (left, right looking out)
            for qi, k in near_pts(x, z):
                if qi == pi: continue
                q = P[qi]
                if abs(q['H'][k] - y) > 0.15: continue
                if k in (0, q['n'] - 1):
                    key = tuple(sorted([(pi, e), (qi, k)]))
                    if key in seen: continue
                    seen.add(key)
                    i_ = _unit(q['X'][1] - q['X'][0], q['Z'][1] - q['Z'][0]) if k == 0 else _unit(q['X'][k - 1] - q['X'][k], q['Z'][k - 1] - q['Z'][k])   # (into the other)
                    if o_[0] * i_[0] + o_[1] * i_[1] < math.cos(math.radians(45)): continue      # (not one going on from the other)
                    Li, Ri = (q['WL'][k], q['WR'][k]) if k == 0 else (q['WR'][k], q['WL'][k])
                    u = _unit(o_[0] + i_[0], o_[1] + i_[1])
                    bad = sweep(x, z, u, min(Lo, Li), min(Ro, Ri), y, (-0.05, -0.015, 0.015, 0.05))
                    if bad: gaps.append((bad[0][0], bad[0][1], 'joint', p['rid'], q['rid'], len(bad)))
                elif e == 0 or e == n - 1:
                    key = (pi, e, 'in')
                    if key in seen: continue
                    seen.add(key)
                    bad = sweep(x, z, (-o_[0], -o_[1]), Ro, Lo, y, (-0.05, -0.015, 0.015))     # (u into the piece: its left is Ro looking out)
                    if bad: gaps.append((bad[0][0], bad[0][1], 'leaves', p['rid'], q['rid'], len(bad)))
        for i in range(n - 1):
            j = i + 1; tx, tz = p['X'][j] - p['X'][i], p['Z'][j] - p['Z'][i]
            hide = (p['F'][i] & 8) and (p['F'][j] & 8)
            if not hide and max(p['H'][i], p['H'][j]) > HT_UP and (tx or tz):           # (off the ground; a segment of no length draws nothing)
                for o in ((-p['WL'][i], -p['WL'][j]), (p['WR'][i], p['WR'][j])):
                    ax, az = p['X'][i] + p['RX'][i] * o[0], p['Z'][i] + p['RZ'][i] * o[0]; bx, bz = p['X'][j] + p['RX'][j] * o[1], p['Z'][j] + p['RZ'][j] * o[1]
                    if (bx - ax) * tx + (bz - az) * tz <= 0: folds.append((round((ax + bx) / 2, 2), round((az + bz) / 2, 2), 'fold', p['rid'])); break
            elif hide:
                u = _unit(tx, tz); mx, mz = (p['X'][i] + p['X'][j]) / 2, (p['Z'][i] + p['Z'][j]) / 2
                bad = sweep(mx, mz, u, min(p['WL'][i], p['WL'][j]), min(p['WR'][i], p['WR'][j]), (p['H'][i] + p['H'][j]) / 2, (0.0,))
                if bad: gaps.append((bad[0][0], bad[0][1], 'hidden', p['rid'], '', len(bad)))
    res['decks that meet with a gap'] = gaps
    res['decks that fold over themselves'] = folds
    # 2. / 4. decks lying over one another: along every drawn piece, every metre, at its middle and 0.6 m in from each
    #    edge, every other deck under or over that point. Of ways that join (sharing a node, or through one or two ways between)
    #    — or a freeway's carriageways of one ref, drawn overlapping — are one pavement: more than 3 cm apart, at any
    #    height, they are one pavement at two heights (2). Any other (ways that cross): closer than the clearance a way
    #    over another keeps (4: CLEAR between the surfaces, heights.py — measured after every rule that moves a height).
    #    (Until 2/12 a joined pair more than a deck's depth apart was counted under 4, as if one crossed the other: ramps
    #    merging into the deck they join, and the two carriageways of I-405 at x ≈ 2455, were "clearances short".)
    over, clear = [], []
    for p in P:
        n = p['n']
        for i in range(n - 1):
            j = i + 1
            if (p['F'][i] & 8) and (p['F'][j] & 8): continue
            L = math.hypot(p['X'][j] - p['X'][i], p['Z'][j] - p['Z'][i]); m = max(1, int(L))
            for s in range(m):
                t = (s + 0.5) / m
                for o in (-0.6, 0.0, 0.6):
                    wl = p['WL'][i] + (p['WL'][j] - p['WL'][i]) * t; wr = p['WR'][i] + (p['WR'][j] - p['WR'][i]) * t
                    off = -wl - o if o < 0 else wr - o if o > 0 else 0.0
                    rx = p['RX'][i] + (p['RX'][j] - p['RX'][i]) * t; rz = p['RZ'][i] + (p['RZ'][j] - p['RZ'][i]) * t
                    x = p['X'][i] + (p['X'][j] - p['X'][i]) * t + rx * off; z = p['Z'][i] + (p['Z'][j] - p['Z'][i]) * t + rz * off
                    y = p['H'][i] + (p['H'][j] - p['H'][i]) * t
                    for h, tag in D.hits(x, z):
                        if tag[0] != 'deck' or h >= y: continue                             # (each pair once: from the upper)
                        qid = PIECE_RID.get(tag[3:6])
                        if qid is None or qid == p['rid']: continue
                        d = y - h
                        if joined(p['rid'], qid) or one_road(p['rid'], qid):
                            if d > 0.03: over.append((round(x, 1), round(z, 1), round(d, 2), p['rid'], qid))
                        elif 0.03 < d < CLEAR - 0.05: clear.append((round(x, 1), round(z, 1), round(d, 2), p['rid'], qid))
    res['decks of ways that join lying over one another, > 3 cm apart'] = over
    # 3. ramp ends off the height of what they join: at a node where a structure ends, every other structure through it
    off_ = []
    for nd, ids in snode.items():
        if len(ids) < 2: continue
        hs = {}
        for rid in ids:
            r = rmap[rid]; k = r['nd'].index(nd); hs[rid] = (height(r['hp'], r['cl'][k]) if r.get('hp') else 0.0, k in (0, len(r['nd']) - 1), r)
        for a in ids:
            if not hs[a][1]: continue
            for b in ids:
                if b == a or (hs[b][1] and b < a): continue
                d = abs(hs[a][0] - hs[b][0])
                if d > 0.03:
                    r = hs[a][2]; k = r['nd'].index(nd); off_.append((round(r['p'][k][0], 1), round(r['p'][k][1], 1), round(d, 2), a, b))
    res['ramp ends off the height of what they join, > 3 cm'] = off_
    res['clearances short, deck over deck'] = clear
    # 4. (and where a deck crosses over a way on the ground without a node: the deck's height there over the street)
    G = collections.defaultdict(list)
    for r in roads:
        if r.get('struct'): continue
        for k in range(len(r['p']) - 1):
            a, b = r['p'][k], r['p'][k + 1]
            for gx in range(int(math.floor(min(a[0], b[0]) / 50)), int(math.floor(max(a[0], b[0]) / 50)) + 1):
                for gz in range(int(math.floor(min(a[1], b[1]) / 50)), int(math.floor(max(a[1], b[1]) / 50)) + 1): G[(gx, gz)].append((r, k))
    low = []
    for r in roads:
        if not r.get('struct') or not r.get('hp'): continue
        for k in range(len(r['p']) - 1):
            a, b = r['p'][k], r['p'][k + 1]; done = set()
            for gx in range(int(math.floor(min(a[0], b[0]) / 50)), int(math.floor(max(a[0], b[0]) / 50)) + 1):
                for gz in range(int(math.floor(min(a[1], b[1]) / 50)), int(math.floor(max(a[1], b[1]) / 50)) + 1):
                    for q, m in G.get((gx, gz), ()):
                        if (id(q), m) in done or set(q['nd']) & set(r['nd']): continue
                        done.add((id(q), m)); c, d = q['p'][m], q['p'][m + 1]
                        rx, rz, sx, sz = b[0] - a[0], b[1] - a[1], d[0] - c[0], d[1] - c[1]; den = rx * sz - rz * sx
                        if abs(den) < 1e-9: continue
                        t = ((c[0] - a[0]) * sz - (c[1] - a[1]) * sx) / den; u = ((c[0] - a[0]) * rz - (c[1] - a[1]) * rx) / den
                        if not (0 < t < 1 and 0 < u < 1): continue
                        y = height(r['hp'], r['cl'][k] + (r['cl'][k + 1] - r['cl'][k]) * t)
                        if HT_UP < y < CLEAR - 0.05: low.append((round(a[0] + rx * t, 1), round(a[1] + rz * t, 1), round(y, 2), r['id'], q['id']))
    res['clearances short, deck over a way on the ground'] = low
    steps, steep_ = ramp_profiles(roads, height, CLEAR=CLEAR)
    res['ramps that climb, level off and climb again'] = steps
    res['ramp grades over the limit (8 %)'] = steep_
    return res


def ramp_profiles(roads, height, LIMIT=0.08, CLEAR=6.6, COVER_TOL=0.005):
    """7, 8. A ramp's profile, along its chain of ways (the map cuts a ramp into ways; each way followed by the ramp
    that goes on from its end, the same ref where there is a choice), between its fixed points: the chain's ends, a node
    it shares with a street or a freeway, where its line runs beside a freeway's (within half their widths and 1.5 m,
    within 20°: there it is tied to the freeway's height), and a tunnel's covered stretch (its road CLEAR under the
    ground: held there by its cover, as a node by what it shares — walls: without it the chain through the I-105 tunnel
    159557645 was one stretch from 6.6 m down to 0 m 2.6 km on, and its climb out of the cut, down–level–up, was counted
    as this fault; with it each side of the tunnel is judged on its own). Sampled every 2 m, its grade over 10 m. Between two fixed
    points (30 m apart or more, climbing or falling 0.3 m or more) a ramp climbs ONCE: its grade, the way it climbs,
    rises from its start and falls to its end with no low between — a place where the grade falls under half of the
    most it reaches both before and after it (that most 2 % or more), or turns back, is a ramp that climbs, levels off
    and climbs again. And nowhere steeper than a ramp's 8 %. → (steps, steep): [x, z, …] each"""
    links = [r for r in roads if r['cls'] == 'motorway_link' and r.get('hp')]
    starts = collections.defaultdict(list)
    for r in links: starts[r['nd'][0]].append(r)
    other = collections.defaultdict(set)
    for r in roads:
        if r['cls'] != 'motorway_link':
            for n in r['nd']: other[n].add(r['cls'])
    fw = [r for r in roads if r['cls'] == 'motorway']; G = collections.defaultdict(list)
    for r in fw:
        for k in range(len(r['p']) - 1):
            (ax, az), (bx, bz) = r['p'][k], r['p'][k + 1]
            for gx in range(int(min(ax, bx) // 40) - 1, int(max(ax, bx) // 40) + 2):
                for gz in range(int(min(az, bz) // 40) - 1, int(max(az, bz) // 40) + 2): G[(gx, gz)].append((r, k))
    def beside(x, z, tx, tz, w):
        for m, k in G.get((int(x // 40), int(z // 40)), ()):
            (ax, az), (bx, bz) = m['p'][k], m['p'][k + 1]; L2 = (bx - ax) ** 2 + (bz - az) ** 2 or 1e-9
            if abs(tx * (bx - ax) + tz * (bz - az)) / math.sqrt(L2) < math.cos(math.radians(20)): continue
            t = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / L2))
            if math.hypot(ax + (bx - ax) * t - x, az + (bz - az) * t - z) <= (w + (m.get('w') or 0)) / 2 + 1.5: return True
        return False
    has_pred = {id(q) for r in links for q in starts.get(r['nd'][-1], ())}
    seen = set(); steps, steep_ = [], []
    for r0 in sorted(links, key=lambda r: id(r) in has_pred):
        if id(r0) in seen: continue
        chain, r = [], r0
        while r is not None and id(r) not in seen:
            seen.add(id(r)); chain.append(r)
            nxt = starts.get(r['nd'][-1], []); same = [q for q in nxt if q['tg'].get('ref') == r['tg'].get('ref')]
            r = (same or nxt or [None])[0]
        pts, off = [], 0.0                                                          # (s along the chain, x, z, y, fixed)
        for r in chain:
            L = r['cl'][-1]; n = max(1, int(L // 2))
            nodes = {round(c, 3): nd for c, nd in zip(r['cl'], r['nd'])}
            for i in range(0 if not pts else 1, n + 1):
                d = L * i / n; k = max(0, min(len(r['cl']) - 2, bisect.bisect_right(r['cl'], d) - 1))
                (ax, az), (bx, bz) = r['p'][k], r['p'][k + 1]; Lk = (r['cl'][k + 1] - r['cl'][k]) or 1e-9; t = (d - r['cl'][k]) / Lk
                x, z = ax + (bx - ax) * t, az + (bz - az) * t
                nd = nodes.get(round(d, 3)) if i in (0, n) else None
                fixed = bool(nd is not None and other.get(nd)) or (r['tg'].get('tunnel') not in (None, 'no') and height(r['hp'], d) <= -CLEAR + COVER_TOL) or beside(x, z, (bx - ax) / Lk, (bz - az) / Lk, r.get('w') or 0)
                pts.append((off + d, x, z, height(r['hp'], d), fixed))
            off += L
        if len(pts) < 6: continue
        S = [q[0] for q in pts]; Y = [q[3] for q in pts]
        def g(i):
            a = bisect.bisect_left(S, S[i] - 5.0); b = min(len(S) - 1, bisect.bisect_right(S, S[i] + 5.0) - 1)
            return (Y[b] - Y[a]) / max(1e-6, S[b] - S[a])
        gr = [g(i) for i in range(len(S))]
        worst = max(range(len(S)), key=lambda i: abs(gr[i]))
        if abs(gr[worst]) > LIMIT + 1e-3: steep_.append((round(pts[worst][1], 1), round(pts[worst][2], 1), round(100 * gr[worst], 1), chain[0]['id']))
        fx = [0] + [i for i in range(1, len(pts) - 1) if pts[i][4]] + [len(pts) - 1]
        for i0, i1 in zip(fx, fx[1:]):
            if S[i1] - S[i0] < 30.0 or abs(Y[i1] - Y[i0]) < 0.3: continue
            sg = 1.0 if Y[i1] > Y[i0] else -1.0; q = [sg * gr[i] for i in range(i0 + 3, i1 - 2)]   # (inside the stretch: the grade's window 5 m clear of its ends)
            if len(q) < 3: continue
            pre = list(itertools.accumulate(q, max)); post = list(itertools.accumulate(q[::-1], max))[::-1]
            best = None
            for i in range(len(q)):
                m = min(pre[i], post[i])
                if m >= 0.02 and q[i] < 0.5 * m and (best is None or q[i] / m < best[0]): best = (q[i] / m, i)
            if best: j = i0 + 3 + best[1]; steps.append((round(pts[j][1], 1), round(pts[j][2], 1), round(100 * gr[j] * sg, 1), round(best[0], 2), chain[0]['id']))
    return steps, steep_


PIECE_RID = {}
